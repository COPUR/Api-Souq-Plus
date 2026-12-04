#!/usr/bin/env python3
"""Gateway acceptance test. Only read-only calls reach agent MCP servers (initialize, tools/list);
tools/call attempts are expected to be blocked by the gateway (403) before reaching any server. Keys are never printed."""
import json, os, glob, re, sys, time, urllib.request, urllib.error
REG=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); GW='http://127.0.0.1:8800'
K=json.load(open(f'{REG}/.secrets/consumers.json'))
products=[json.load(open(f)) for f in sorted(glob.glob(f'{REG}/registry/products/*.json'))]
tribes=[json.load(open(f)) for f in sorted(glob.glob(f'{REG}/registry/tribes/*.json'))]
res=[]
def req(method,path,key=None,body=None,hdr=None):
    h={'accept':'application/json, text/event-stream','content-type':'application/json'}|(hdr or {})
    if key: h['apikey']=K[key]
    r=urllib.request.Request(GW+path,data=json.dumps(body).encode() if body is not None else None,headers=h,method=method)
    try: x=urllib.request.urlopen(r,timeout=15); return x.status,dict(x.headers),x.read().decode()
    except urllib.error.HTTPError as e: return e.code,dict(e.headers),e.read().decode()
def ok(name,cond,detail=''):
    res.append((name,bool(cond),detail)); print(('PASS ' if cond else 'FAIL ')+name+(f'  [{detail}]' if detail else ''))
def body_json(t):
    for l in t.splitlines():
        if l.startswith('data:'): t=l[5:]
    try: return json.loads(t)
    except Exception: return None
INIT={"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"apigw-test","version":"1"}}}
LIST={"jsonrpc":"2.0","id":2,"method":"tools/list"}
for p in products:
    pid=p['id']
    s,h,b=req('GET',f'/registry/{pid}'); ok(f'{pid}: kayıt API anahtarsız reddedildi',s==401,s)
    s,h,b=req('GET',f'/registry/{pid}','portal-readonly'); j=body_json(b) or {}
    hl={k.lower():v for k,v in h.items()}
    ok(f'{pid}: kayıt API yetkili geçti',s==200 and j.get('id')==pid,s)
    ok(f'{pid}: correlation-id başlığı',bool(hl.get('x-correlation-id')))
    ok(f'{pid}: oran sınırı başlığı',('ratelimit-limit' in hl) or ('x-ratelimit-limit-minute' in hl), hl.get('ratelimit-limit'))
    ok(f'{pid}: NFR sınıfı başlığı',hl.get('x-nfr-class')==p['nfrClass'],hl.get('x-nfr-class'))
    m=p['mcpServers'][0]; sq=m['id'][4:]
    s,h,b=req('POST',m['gatewayPath'],body=LIST); ok(f'{pid}: MCP anahtarsız reddedildi',s==401,s)
    other=next(x for x in K if x not in (sq,'portal-readonly','kai-monitor') and not x.startswith('cicd'))
    s,h,b=req('POST',m['gatewayPath'],other,body=LIST); ok(f'{pid}: MCP başka squad anahtarı reddedildi (ACL)',s==403,s)
    s,h,b=req('POST',m['gatewayPath'],'portal-readonly',body=INIT); ok(f'{pid}: MCP initialize (portal)',s==200,s)
    sid={k.lower():v for k,v in h.items()}.get('mcp-session-id')
    s,h,b=req('POST',m['gatewayPath'],'portal-readonly',body=LIST,hdr={'mcp-session-id':sid} if sid else None); j=body_json(b) or {}
    n=len(((j.get('result') or {}).get('tools')) or [])
    ok(f'{pid}: MCP tools/list gateway üzerinden',s==200 and n==len(m['tools']),f'{n} araç')
    s,h,b=req('POST',m['gatewayPath'],'portal-readonly',body={"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"whoami","arguments":{}}})
    ok(f'{pid}: salt-okur tüketicinin tools/call çağrısı engellendi',s==403,s)
# owner squad: delete tools blocked at gateway (never reaches the server)
p=products[0]; m=p['mcpServers'][0]; sq=m['id'][4:]
s,h,b=req('POST',m['gatewayPath'],sq,body={"jsonrpc":"2.0","id":9,"method":"tools/call","params":{"name":"delete_task","arguments":{}}})
ok(f'{p["id"]}: sahibi squad için bile silme aracı engellendi',s==403 and 'delete' in b,s)
if C:=None: pass
# tribe shared MCP
t=tribes[0]; m=t['sharedMcp'][0]
s,h,b=req('POST',m['gatewayPath'],'portal-readonly',body=LIST); ok(f'{t["id"]}: tribe CI/CD MCP tools/list',s==200,s)
# rate limit on a deneysel product
dp=next(p for p in products if p['nfrClass']=='deneysel'); lim=json.load(open(f'{REG}/nfr-classes/classes.json'))['deneysel']['rateLimit']['minute']
codes=[req('GET',f'/registry/{dp["id"]}','kai-monitor')[0] for _ in range(lim+2)]
ok(f'{dp["id"]}: oran sınırı devreye girdi (dakikada {lim})',429 in codes,f'ilk 429 #{codes.index(429)+1 if 429 in codes else "-"}')
# health + metrics
time.sleep(1)
mt=urllib.request.urlopen('http://127.0.0.1:8802/metrics',timeout=5).read().decode()
ok('prometheus metrikleri',('kong_http_requests_total' in mt) and ('kong_upstream_target_health' in mt))
healthy=len(re.findall(r'kong_upstream_target_health\{[^}]*state="healthy"[^}]*\} 1',mt)); total=len({x for x in re.findall(r'kong_upstream_target_health\{upstream="([^"]+)"',mt)})
ok('upstream sağlık kontrolü (aktif)',healthy>=total and total>=24,f'{healthy}/{total} sağlıklı')
st=json.loads(urllib.request.urlopen('http://127.0.0.1:8802/status',timeout=5).read()); ok('kong status',st.get('server',{}).get('connections_active',0)>=0)
# logs must not contain any key
time.sleep(1)
lg=open(f'{REG}/gateway/logs/access.log').read() if os.path.exists(f'{REG}/gateway/logs/access.log') else ''
ok('erişim kaydı var ve anahtar içermiyor',lg and not any(v in lg for v in K.values()),f'{len(lg.splitlines())} satır')
f=sum(1 for r in res if not r[1]); print(f'\nSONUÇ: {len(res)-f}/{len(res)} geçti, {f} kaldı')
json.dump([{'test':a,'ok':b,'detail':str(c)} for a,b,c in res],open(f'{REG}/reports/test-latest.json','w'),indent=1,ensure_ascii=False)
sys.exit(1 if f else 0)
