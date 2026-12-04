#!/usr/bin/env python3
"""Builds registry/products/*.json and registry/tribes/*.json from real sources (read-only):
Kaneo snapshot (tools/.cache-kaneo/snapshot.json), estate CSVs, repo scan (scan.json), live MCP probe.
Manual fields in existing product files (nfrClass, lifecycle, environment, owner.notes) are preserved."""
import json, csv, os, re, sys, urllib.request, datetime
REG=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PM=os.path.dirname(REG)
J=lambda p: json.load(open(p))
seed=J(f'{REG}/registry/seed.json'); snap=J(f'{REG}/tools/.cache-kaneo/snapshot.json'); scan=J(f'{REG}/tools/.cache-kaneo/scan.json')
prdidx=J(f'{PM}/prd-index.json')
dmap=[r for r in csv.DictReader(open(f'{PM}/estate/copur-domain-map.csv')) if r['fork']!='yes']
edges=list(csv.DictReader(open(f'{PM}/estate/copur-dependency-edges.csv')))
repomap={r['repo']:r for r in dmap}
NOW=datetime.datetime.now().astimezone().isoformat(timespec='seconds')
def mcp_probe(port):
    h={"content-type":"application/json","accept":"application/json, text/event-stream"}
    def rpc(body,sid=None):
        hh=dict(h); 
        if sid: hh['mcp-session-id']=sid
        r=urllib.request.urlopen(urllib.request.Request(f"http://127.0.0.1:{port}/mcp",json.dumps(body).encode(),hh),timeout=8)
        t=r.read().decode(); sid=r.headers.get('mcp-session-id') or sid
        for line in t.splitlines():
            if line.startswith('data:'): t=line[5:]
        return (json.loads(t) if t.strip().startswith('{') else None), sid
    try:
        hl=urllib.request.urlopen(f"http://127.0.0.1:{port}/health",timeout=4).status
        d,sid=rpc({"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"api-registry-probe","version":"1"}}})
        info=d['result'].get('serverInfo',{}); proto=d['result'].get('protocolVersion')
        try: rpc({"jsonrpc":"2.0","method":"notifications/initialized"},sid)
        except Exception: pass
        d2,_=rpc({"jsonrpc":"2.0","id":2,"method":"tools/list"},sid)
        tools=[t['name'] for t in d2['result']['tools']]
        return {'health':'up' if hl==200 else f'http {hl}','server':info.get('name','unknown'),'version':info.get('version','unknown'),'protocolVersion':proto,'tools':tools}
    except Exception as e:
        return {'health':'down','server':'unknown','version':'unknown','protocolVersion':'unknown','tools':[],'error':type(e).__name__}
WRITE_TOOLS=re.compile(r'^(create|update|delete|move|duplicate|attach|detach|set)_')
def mcp_entry(squad,port,ws,scope,product=None):
    p=mcp_probe(port); name=f'{squad}-agent' if not squad.startswith('cicd') else (f'{squad}-agent')
    return {'id':f'mcp-{squad}','name':f'agent-squads-mcp-{squad}-agent-1','agent':name,'scope':scope,'transport':'streamable-http','endpoint':f'http://127.0.0.1:{port}/mcp','port':port,
            'health':p['health'],'server':p['server'],'version':p['version'],'protocolVersion':p['protocolVersion'],'tools':p['tools'],
            'writeTools':[t for t in p['tools'] if WRITE_TOOLS.match(t)],'gatewayPath':f'/mcp/{squad}','lastProbe':NOW}
def kaneo_ws(wsid): return next(w for w in snap['workspaces'] if w['id']==wsid)
def domain_cards(w,repo):
    out=[]
    for t in w['boards'].get('DOM',[]):
        if re.search(r'(?<![\w-])'+re.escape(repo)+r'(?![\w-])',t['description']) or re.search(r'COPUR/'+re.escape(repo)+r'\b',t['description']):
            out.append({'ticket':f"DOM-{t['number']}",'taskId':t['id'],'title':re.sub(r'^\[domain:[^\]]+\]\s*','',t['title']),'status':t['status']})
    return out
HOSTSKIP=re.compile(r'\.example$|example\.|\.invalid$|attacker|test|sample|dummy|foo|bar\.|your-|acme-?staging|iso\.org|pcisecuritystandards|w3|centralbank|bis\.org|europa\.eu|vite\.dev|\.md$')
def build_repo(repo,w,squad):
    s=scan.get(repo,{'status':'not-scanned'}); m=repomap.get(repo,{})
    prd=None
    for t in w['boards'].get('PRD',[]):
        if t['title']==repo: prd={'ticket':f"PRD-{t['number']}",'taskId':t['id'],'status':t['status']}
    exists = bool(m) and m.get('empty')!='True'
    return {'name':repo,'github':f'https://github.com/COPUR/{repo}' if m else 'unknown (GitHub listesinde yok, kartlarda planlanmış)',
            'exists':exists,'language':m.get('language') or 'unknown','domain':m.get('domain') or 'unknown','placementConfidence':m.get('confidence') or 'unknown',
            'squad':squad,'kaneo':{'productCard':prd,'domainCards':domain_cards(w,repo)},
            'scan':{'status':s.get('status'),'source':s.get('source','unknown'),'sha':s.get('sha') or 'unknown','filesScanned':s.get('files_scanned',0)}}
def ev_squad(repo):
    src=open(os.path.expanduser('~/Downloads/kaneo/deploy/agent-squads/repos.mjs')).read()
    m=re.search(r'repo:\s*"'+re.escape(repo)+r'",[\s\S]{0,120}?squad:\s*"([a-z]+)"',src)
    return m[1] if m else 'unknown'
products=[]; tribes=[]
for ws in seed['workspaces']:
    w=kaneo_ws(ws['id'])
    cicd=ws['cicd']; csq=cicd['agent'].replace('-agent','')
    tribe={'id':ws['slug'],'name':ws['name'],'kaneoWorkspaceId':ws['id'],'kaneoBoards':[p['slug'] for p in w['projects']],
           'sharedMcp':[mcp_entry(csq,cicd['port'],ws['id'],'tribe')],'products':[p['slug'] for p in ws['products']],'updatedAt':NOW}
    tribes.append(tribe)
    for pd in ws['products']:
        if pd.get('repoRule','').startswith('prd:'):
            pre=pd['repoRule'][4:]
            names=sorted({t['title'] for t in w['boards'].get('PRD',[])}|{r['repo'] for r in dmap if r['product']==pd['estateProduct']})
            names=[n for n in names if n.startswith(pre) and not (pre=='EV_PNC_' and n.startswith('EV_PnC_Consent_'))]
        else:
            names=sorted(r['repo'] for r in dmap if r['product']==pd['estateProduct'])
        repos=[build_repo(n,w,(ev_squad(n) if ws['slug']=='ev-pnc' else pd['squads'][0])) for n in names]
        apis=[]; integ=[]; events=[]
        for r in repos:
            s=scan.get(r['name'],{})
            for a in s.get('apis',[]):
                apis.append({'repo':r['name'],**a,'squad':r['squad'],'domain':r['domain'],'status':'declared-in-code' if a['type']=='rest' else 'spec-file',
                             'gateway':'not-routed (servis yerelde çalışmıyor)'})
            for e in s.get('events',[]):
                ch=e['channel']; 
                if '${' in ch: ch=re.sub(r'.*:([^}]+)\}.*',r'\1',ch)
                events.append({'repo':r['name'],'channel':ch,'source':e['source'],'direction':e.get('direction','unknown'),'file':e['file']})
            for nm,v in s.get('integrations',{}).items():
                integ.append({'repo':r['name'],'target':nm,'kind':'platform-dependency','category':v['category'],'direction':v['direction'],'protocol':v['protocol'],
                              'owner':'unknown','evidence':v['evidence'],'domain':r['domain'],'kaneoCards':[c['ticket'] for c in r['kaneo']['domainCards']]})
            for h,f in s.get('external_hosts',{}).items():
                if HOSTSKIP.search(h): continue
                integ.append({'repo':r['name'],'target':h,'kind':'external-system','category':'external-http','direction':'outbound','protocol':'https',
                              'owner':'external','evidence':[f],'domain':r['domain'],'kaneoCards':[c['ticket'] for c in r['kaneo']['domainCards']]})
        # events become messaging integrations
        NOISE={'messages','schemas','securitySchemes','messageTraits','components','servers','channels','operations','info','webhook','root-events'}
        events=[e for e in events if e['channel'] not in NOISE]
        for e in events:
            integ.append({'repo':e['repo'],'target':f"topic:{e['channel']}",'kind':'event-channel','category':'messaging','direction':e['direction'],'protocol':'kafka/async' if e['source']!='asyncapi' else 'asyncapi',
                          'owner':'unknown','evidence':[e['file']],'domain':next((r['domain'] for r in repos if r['name']==e['repo']),'unknown'),'kaneoCards':[]})
        p={'id':pd['slug'],'name':pd['name'],'workspace':{'id':ws['slug'],'name':ws['name'],'kaneoWorkspaceId':ws['id']},
           'owner':{'tribe':ws['name'],'squads':pd['squads']},'lifecycle':pd['lifecycle'],'environment':'local (Mac, Docker Desktop)','nfrClass':pd['nfrClass'],
           'kaneo':{'productCards':[r['kaneo']['productCard'] for r in repos if r['kaneo']['productCard']],
                    'domainCards':sorted({json.dumps(c,sort_keys=True) for r in repos for c in r['kaneo']['domainCards']}),
                    'noProductBoard': 'PRD' not in tribe['kaneoBoards']},
           'repositories':repos,'apis':apis,'integrations':integ,
           'mcpServers':[mcp_entry(sq,seed['mcpPorts'][sq],ws['id'],'squad',pd['slug']) for sq in pd['squads']],
           'gateway':{'registryApi':f"/registry/{pd['slug']}",'mcpRoutes':[f'/mcp/{sq}' for sq in pd['squads']]},
           'updatedAt':NOW}
        p['kaneo']['domainCards']=[json.loads(x) for x in p['kaneo']['domainCards']]
        f=f"{REG}/registry/products/{pd['slug']}.json"
        if os.path.exists(f):
            old=J(f)
            for k in ('nfrClass','lifecycle','environment'): p[k]=old.get(k,p[k])
            if 'notes' in old.get('owner',{}): p['owner']['notes']=old['owner']['notes']
        products.append(p)
# inter-product edges from estate dependency graph
r2p={r['name']:p['id'] for p in products for r in p['repositories']}
agg={}
for e in edges:
    a,b=r2p.get(e['from']),r2p.get(e['to'])
    if not(a and b and a!=b) or e['used_for_grouping']!='True' or e['type'].startswith('copy/version'): continue
    k=(a,b); g=agg.setdefault(k,{'pairs':set(),'types':set(),'hits':0,'evidence':set(),'docOnly':True})
    g['pairs'].add(f"{e['from']} -> {e['to']}"); g['types'].add(e['type'].split(' ')[0]); g['hits']+=int(e['hits'] or 0)
    for ev in re.split(r';\s*',e['evidence']):
        g['evidence'].add(ev)
        if not re.search(r'\.md$|^url:.*\.md$',ev.strip()): g['docOnly']=False
for (a,b),g in agg.items():
    P=next(p for p in products if p['id']==a)
    P['integrations'].append({'repo':'(çoklu)','target':f"product:{b}",'kind':'product-dependency','category':'internal-product','direction':'outbound',
        'protocol':'/'.join(sorted(g['types'])),'owner':b,'strength':'yalnız doküman atfı' if g['docOnly'] else 'kod/CI/yapılandırma atfı',
        'repoPairs':sorted(g['pairs'])[:20],'repoPairCount':len(g['pairs']),'hits':g['hits'],'evidence':sorted(g['evidence'])[:8],'domain':'unknown','kaneoCards':[]})
for t in tribes:
    w=kaneo_ws(t['kaneoWorkspaceId']); used={c['taskId'] for p in products if p['workspace']['id']==t['id'] for c in p['kaneo']['domainCards']+p['kaneo']['productCards']}
    t['unplacedKaneoCards']=[{'ticket':f"{b}-{x['number']}",'taskId':x['id'],'title':x['title'],'product':'unknown','reason':'kartta repo/ürün belirtilmemiş ya da harita kartı'}
                             for b in ('PRD','DOM') for x in w['boards'].get(b,[]) if x['id'] not in used]
for p in products: json.dump(p,open(f"{REG}/registry/products/{p['id']}.json",'w'),indent=1,ensure_ascii=False)
for t in tribes: json.dump(t,open(f"{REG}/registry/tribes/{t['id']}.json",'w'),indent=1,ensure_ascii=False)
for p in products: print(f"{p['id']:28} repos={len(p['repositories']):2} apis={len(p['apis']):4} integ={len(p['integrations']):3} mcp={len(p['mcpServers'])} tools={[len(m['tools']) for m in p['mcpServers']]}")
