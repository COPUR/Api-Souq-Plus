#!/usr/bin/env python3
"""Generates from registry/: catalog/catalog.json, catalog/catalog-info.yaml (Backstage), catalog/products/*.json (registry API body),
docs/products/*.md, docs/dependency-graph.md, gateway/kong.template.yml (no secrets, committed) and
gateway/generated/kong.yml (with consumer keys from .secrets/, git-ignored, mode 600). Never prints keys."""
import json, os, glob, re, secrets, collections, datetime, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from yamlmini import dump, dump_all
REG=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J=lambda p: json.load(open(p))
C=J(f'{REG}/nfr-classes/classes.json'); COMMON=C['_common']
products=[J(f) for f in sorted(glob.glob(f'{REG}/registry/products/*.json'))]
tribes=[J(f) for f in sorted(glob.glob(f'{REG}/registry/tribes/*.json'))]
NOW=datetime.datetime.now().astimezone().isoformat(timespec='seconds')
GW={'proxy':'http://127.0.0.1:8800','status':'http://127.0.0.1:8802/status','metrics':'http://127.0.0.1:8802/metrics','admin':'kapalı (admin_listen off)','image':'kong:3.9 (Kong Gateway OSS, Apache-2.0)','mode':'DB-less declarative'}
def counts(p):
    a=collections.Counter(x['type'] for x in p['apis']); i=collections.Counter(x['kind'] for x in p['integrations'])
    return {'apis':len(p['apis']),'apiByType':dict(a),'integrations':len(p['integrations']),'integrationByKind':dict(i),'mcpServers':len(p['mcpServers']),'repositories':len(p['repositories']),'repositoriesExisting':sum(r['exists'] for r in p['repositories'])}
# ---------- product-level graph
edges=[]
for p in products:
    for x in p['integrations']:
        if x['kind']=='product-dependency': edges.append({'from':p['id'],'to':x['owner'],'strength':x.get('strength'),'pairs':x.get('repoPairCount',1)})
# ---------- catalog.json
os.makedirs(f'{REG}/catalog/products',exist_ok=True)
cat={'generatedAt':NOW,'gateway':GW,'nfrClasses':{k:v for k,v in C.items() if not k.startswith('_')},
     'tribes':[{k:t[k] for k in('id','name','kaneoWorkspaceId','kaneoBoards','products','unplacedKaneoCards')}|{'sharedMcp':t['sharedMcp']} for t in tribes],
     'products':[p|{'counts':counts(p)} for p in products],'productGraph':edges,
     'totals':{'products':len(products),'apis':sum(len(p['apis']) for p in products),'integrations':sum(len(p['integrations']) for p in products),
               'mcpServers':sum(len(p['mcpServers']) for p in products)+sum(len(t['sharedMcp']) for t in tribes)}}
json.dump(cat,open(f'{REG}/catalog/catalog.json','w'),indent=1,ensure_ascii=False)
json.dump({k:cat[k] for k in('generatedAt','gateway','totals','productGraph')}|{'products':[{'id':p['id'],'name':p['name'],'workspace':p['workspace']['name'],'nfrClass':p['nfrClass'],'counts':counts(p),'href':f"/registry/{p['id']}"} for p in products]},
          open(f'{REG}/catalog/products/_index.json','w'),indent=1,ensure_ascii=False)
for p in products: json.dump(p|{'counts':counts(p)},open(f"{REG}/catalog/products/{p['id']}.json",'w'),indent=1,ensure_ascii=False)
# ---------- Backstage catalog-info.yaml
def ent(kind,name,spec,title=None,desc=None,ann=None,tags=None,links=None,ns='default'):
    md={'name':name,'namespace':ns}
    if title: md['title']=title
    if desc: md['description']=desc[:400]
    if ann: md['annotations']=ann
    if tags: md['tags']=tags
    if links: md['links']=links
    return {'apiVersion':'backstage.io/v1alpha1','kind':kind,'metadata':md,'spec':spec}
san=lambda s: re.sub(r'[^a-z0-9-]+','-',s.lower()).strip('-')[:63]
docs=[]
for t in tribes:
    docs.append(ent('Domain',t['id'],{'owner':f"group:tribe-{t['id']}"},title=t['name'],ann={'kaneo/workspace-id':t['kaneoWorkspaceId']}))
    docs.append(ent('Group',f"tribe-{t['id']}",{'type':'tribe','children':[]},title=t['name']))
    for m in t['sharedMcp']:
        docs.append(ent('API',m['id'],{'type':'mcp','lifecycle':'experimental','owner':f"group:tribe-{t['id']}",'definition':dump({'transport':m['transport'],'gatewayPath':m['gatewayPath'],'server':m['server'],'version':m['version'],'tools':m['tools']})},
                        title=f"{m['agent']} MCP",ann={'apigw/route':m['gatewayPath'],'mcp/port':str(m['port'])},tags=['mcp','tribe-shared']))
squads=set()
for p in products:
    sysn=p['id']; w=p['workspace']['id']
    links=[{'url':f"http://127.0.0.1:8800/registry/{p['id']}",'title':'Kayıt API (gateway)'}]
    docs.append(ent('System',sysn,{'owner':f"group:squad-{p['owner']['squads'][0]}",'domain':w},title=p['name'],
        ann={'kaneo/workspace-id':p['workspace']['kaneoWorkspaceId'],'kaneo/product-cards':','.join(c['ticket'] for c in p['kaneo']['productCards']) or 'yok',
             'kaneo/domain-cards':','.join(c['ticket'] for c in p['kaneo']['domainCards']) or 'yok','apigw/nfr-class':p['nfrClass']},tags=[p['nfrClass'],p['lifecycle']],links=links))
    for sq in p['owner']['squads']:
        if sq not in squads:
            squads.add(sq); docs.append(ent('Group',f'squad-{sq}',{'type':'squad','parent':f'tribe-{w}','children':[]},title=f'{sq} squad'))
    dep_targets=[x['owner'] for x in p['integrations'] if x['kind']=='product-dependency']
    for r in p['repositories']:
        cn=san(r['name']); prov=[]
        for i,a in enumerate([a for a in p['apis'] if a['repo']==r['name'] and a['type']!='rest']):
            an=san(f"{r['name']}-{a['type']}-{a.get('name') or i}")[:63].strip('-')
            prov.append(an)
            url=f"https://github.com/COPUR/{r['name']}/blob/HEAD/{a['spec']}" if a.get('spec') else None
            docs.append(ent('API',an,{'type':a['type'] if a['type']!='rest' else 'openapi','lifecycle':'experimental','owner':f"group:squad-{r['squad']}",'system':sysn,
                 'definition':{'$text':url} if url else dump(a)},title=a.get('name'),ann={'github.com/project-slug':f"COPUR/{r['name']}",'apigw/route':'not-routed'}))
        rest=[a for a in p['apis'] if a['repo']==r['name'] and a['type']=='rest']
        if rest:
            an=san(f"{r['name']}-code-routes"); prov.append(an)
            docs.append(ent('API',an,{'type':'rest-routes','lifecycle':'experimental','owner':f"group:squad-{r['squad']}",'system':sysn,
                 'definition':'\n'.join(f"{a.get('method','ANY')} {a['path']}  ({a['file']})" for a in rest)},title=f"{r['name']} kod rotaları",
                 desc=f"Koddan taranan {len(rest)} rota (spec dosyası değil).",ann={'apigw/route':'not-routed'}))
        integ=sorted({x['target'] for x in p['integrations'] if x['repo']==r['name'] and x['kind']=='platform-dependency'})
        docs.append(ent('Component',cn,{'type':'service' if (rest or prov) else 'library','lifecycle':'experimental' if r['exists'] else 'planned','owner':f"group:squad-{r['squad']}",'system':sysn,
             'providesApis':prov,'dependsOn':[f"resource:{san(x)}" for x in integ]},title=r['name'],
             ann={'github.com/project-slug':f"COPUR/{r['name']}" if r['exists'] else 'unknown','kaneo/product-card':(r['kaneo']['productCard'] or {}).get('ticket','yok'),
                  'kaneo/domain-cards':','.join(c['ticket'] for c in r['kaneo']['domainCards']) or 'yok','apigw/scan-sha':r['scan']['sha']},tags=[t for t in [san(r['language'])] if t and t!='unknown']))
    for m in p['mcpServers']:
        docs.append(ent('API',m['id'],{'type':'mcp','lifecycle':'experimental','owner':f"group:squad-{m['id'][4:]}",'system':sysn,
             'definition':dump({'transport':m['transport'],'gatewayPath':m['gatewayPath'],'server':m['server'],'version':m['version'],'tools':m['tools']})},
             title=f"{m['agent']} MCP",ann={'apigw/route':m['gatewayPath'],'mcp/port':str(m['port'])},tags=['mcp']))
res=set()
for p in products:
    for x in p['integrations']:
        if x['kind']=='platform-dependency' and san(x['target']) not in res:
            res.add(san(x['target'])); docs.append(ent('Resource',san(x['target']),{'type':x['category'],'owner':'group:platform-shared'},title=x['target']))
docs.append(ent('Group','platform-shared',{'type':'platform','children':[]},title='Ortak platform kaynakları'))
open(f'{REG}/catalog/catalog-info.yaml','w').write('# Üretildi: tools/generate.py — elle düzenlemeyin; kaynak registry/\n'+dump_all(docs))
# ---------- docs
def md_table(rows,hdr):
    return '| '+' | '.join(hdr)+' |\n|'+'---|'*len(hdr)+'\n'+''.join('| '+' | '.join(str(c).replace('|','/').replace('\n',' ') for c in r)+' |\n' for r in rows)
os.makedirs(f'{REG}/docs/products',exist_ok=True)
for p in products:
    c=counts(p); L=[f"# {p['name']}\n",f"Tribe: **{p['workspace']['name']}** · Sahip squad: {', '.join(p['owner']['squads'])} · NFR sınıfı: **{p['nfrClass']}** · Yaşam döngüsü: {p['lifecycle']} · Ortam: {p['environment']}\n",
       f"Kaneo ürün kartları: {', '.join(x['ticket']+' ('+x['status']+')' for x in p['kaneo']['productCards']) or 'yok (bu tribe’da ürün panosu yok)'}  \nKaneo domain kartları: {', '.join(x['ticket']+' '+x['title'] for x in p['kaneo']['domainCards']) or 'unknown'}\n",
       f"Gateway: kayıt API `GET {GW['proxy']}/registry/{p['id']}` · MCP: {', '.join('`'+GW['proxy']+x+'`' for x in p['gateway']['mcpRoutes'])}\n",
       f"Sayılar: {c['apis']} API ({', '.join(f'{k} {v}' for k,v in c['apiByType'].items()) or 'yok'}), {c['integrations']} entegrasyon, {c['mcpServers']} MCP sunucusu, {c['repositories']} repo ({c['repositoriesExisting']} mevcut)\n",
       "## Repolar\n",md_table([[r['name'],r['squad'],r['domain'],'var' if r['exists'] else 'planlı / GitHub’da yok',r['scan']['sha'],(r['kaneo']['productCard'] or {}).get('ticket','-'),', '.join(x['ticket'] for x in r['kaneo']['domainCards']) or '-'] for r in p['repositories']],['Repo','Squad','Domain','Durum','Taranan commit','Ürün kartı','Domain kartları']),
       "\n## 1. API’ler\n",(md_table([[a['repo'],a['type'],a.get('method',''),a.get('path') or a.get('name',''),a['file'],a['gateway']] for a in p['apis']],['Repo','Tür','Metot','Yol / ad','Dosya','Gateway']) if p['apis'] else 'Bulunamadı (unknown).\n'),
       "\n## 2. Entegrasyon noktaları\n",(md_table([[x['repo'],x['kind'],x['target'],x['category'],x['direction'],x['protocol'],x['owner'],x.get('strength',''),x['domain'],', '.join(x['kaneoCards']) or '-',', '.join(x['evidence'][:2])] for x in p['integrations']],['Repo','Tür','Hedef','Kategori','Yön','Protokol','Sahip','Güç','Domain','Kart','Kanıt']) if p['integrations'] else 'Bulunamadı (unknown).\n'),
       "\n## 3. MCP sunucuları\n",md_table([[m['name'],m['transport'],m['port'],m['gatewayPath'],m['server']+' '+m['version'],m['health'],len(m['tools']),', '.join(m['tools'])] for m in p['mcpServers']],['Ad','Taşıma','Port','Gateway yolu','Sunucu','Sağlık','Araç','Araç listesi'])]
    open(f"{REG}/docs/products/{p['id']}.md",'w').write('\n'.join(L))
g=['# Ürünler arası bağımlılık grafiği\n','Kaynak: `~/kaneo-pm-work/estate/copur-dependency-edges.csv` (katalog/araç/gürültü atıfları hariç). Kalın ok = kod/CI/yapılandırma atfı, kesikli ok = yalnız doküman atfı. Sayı = repo çifti.\n','```mermaid','flowchart LR']
for t in tribes:
    g.append(f'  subgraph T_{t["id"].replace("-","_")}["{t["name"]}"]')
    for pid in t['products']: g.append(f'    {pid.replace("-","_")}["{next(p["name"] for p in products if p["id"]==pid)}"]')
    g.append('  end')
for e in edges: g.append(f'  {e["from"].replace("-","_")} {"==>" if e["strength"]!="yalnız doküman atfı" else "-.->"}|{e["pairs"]}| {e["to"].replace("-","_")}')
g.append('```\n'); g.append('## Ortak platform bağımlılıkları (ürün → teknoloji)\n```mermaid\nflowchart LR')
seen=set()
for p in products:
    for x in p['integrations']:
        if x['kind']=='platform-dependency' and (p['id'],x['target']) not in seen:
            seen.add((p['id'],x['target'])); g.append(f'  {p["id"].replace("-","_")} --> {san(x["target"]).replace("-","_")}(["{x["target"]}"])')
g.append('```\n'); open(f'{REG}/docs/dependency-graph.md','w').write('\n'.join(g))
# ---------- Kong declarative config
SEC=f'{REG}/.secrets'; os.makedirs(SEC,exist_ok=True); os.chmod(SEC,0o700)
kf=f'{SEC}/consumers.json'; keys=J(kf) if os.path.exists(kf) else {}
consumers=[]
def consumer(u,groups):
    if u not in keys: keys[u]=secrets.token_urlsafe(32)
    consumers.append({'username':u,'custom_id':u,'tags':['apigw'],'acls':[{'group':g} for g in groups],'keyauth_credentials':[{'key':'{{KEY:%s}}'%u}]})
tribe_of={}
for t in tribes:
    for m in t['sharedMcp']: consumer(m['id'][4:],[f"squad:{m['id'][4:]}",f"tribe:{t['id']}"])
    for pid in t['products']: tribe_of[pid]=t['id']
for p in products:
    for sq in p['owner']['squads']:
        if not any(c['username']==sq for c in consumers): consumer(sq,[f'squad:{sq}',f"tribe:{p['workspace']['id']}"])
consumer('portal-readonly',['role:portal']); consumer('kai-monitor',['role:monitor'])
def rl(r): return {'name':'rate-limiting','config':{'minute':r['minute'],'hour':r['hour'],'policy':'local','limit_by':'consumer','fault_tolerant':True,'hide_client_headers':False}}
def guard(cls):
    ro=','.join('["%s"]=true'%m for m in COMMON['mcpReadOnlyMethods'])
    return {'name':'post-function','config':{'access':[f'''local cjson = require "cjson.safe"
local RO = {{{ro}}}
local DENY_WRITE = {str(cls['mcpDenyWriteTools']).lower()}
local DENY_DELETE = {str(cls['mcpDenyDeleteTools']).lower()}
if kong.request.get_method() ~= "POST" then return end
local c = kong.client.get_consumer()
local readonly = c and (c.username == "portal-readonly" or c.username == "kai-monitor")
local body = kong.request.get_raw_body()
if not body then return kong.response.exit(413, {{ message = "MCP body missing or too large" }}) end
local d = cjson.decode(body)
if type(d) ~= "table" then return kong.response.exit(400, {{ message = "invalid JSON-RPC body" }}) end
local msgs = d[1] and d or {{ d }}
for _, m in ipairs(msgs) do
  local meth = type(m) == "table" and m.method or nil
  if readonly and meth and not RO[meth] then
    return kong.response.exit(403, {{ message = "read-only consumer: method not allowed", method = meth }})
  end
  if meth == "tools/call" then
    local name = type(m.params) == "table" and m.params.name or ""
    if DENY_DELETE and string.find(name, "^delete_") then
      return kong.response.exit(403, {{ message = "NFR: delete tools are blocked at the gateway", tool = name }})
    end
    if DENY_WRITE and (string.find(name, "^create_") or string.find(name, "^update_") or string.find(name, "^move_") or string.find(name, "^duplicate_") or string.find(name, "^attach_") or string.find(name, "^detach_") or string.find(name, "^set_")) then
      return kong.response.exit(403, {{ message = "NFR critical: write tools are blocked at the gateway", tool = name }})
    end
  end
end''']}}
def common_route_plugins(cls,mcp):
    r=cls['mcpRateLimit'] if mcp else cls['rateLimit']
    return [{'name':'key-auth','config':{'key_names':['apikey'],'hide_credentials':True,'key_in_query':False,'key_in_body':False}},rl(r),
            {'name':'request-size-limiting','config':{'allowed_payload_size':cls['requestSizeMb'],'size_unit':'megabytes','require_content_length':False}}]
def hc(path):
    h=COMMON['healthcheck']
    return {'active':{'type':'http','http_path':path,'timeout':2,'concurrency':2,'healthy':{'interval':h['intervalSec'],'successes':h['healthySuccesses'],'http_statuses':[200]},
                      'unhealthy':{'interval':h['intervalSec'],'http_failures':h['unhealthyFailures'],'tcp_failures':h['unhealthyFailures'],'timeouts':h['unhealthyFailures'],'http_statuses':[429,500,502,503,504]}},
            'passive':{'type':'http','healthy':{'successes':3,'http_statuses':[200,201,202,204,301,302,304,400,401,403,404]},
                       'unhealthy':{'http_failures':h['passiveFailures'],'tcp_failures':h['passiveFailures'],'timeouts':h['passiveFailures'],'http_statuses':[500,502,503,504]}}}
services=[]; upstreams=[]
upstreams.append({'name':'up-catalog','algorithm':'round-robin','targets':[{'target':'apigw-catalog:8080','weight':100}],'healthchecks':hc('/healthz'),'tags':['apigw']})
def mcp_service(m,cls,allow,product,tribe):
    up=f"up-{m['id']}"
    upstreams.append({'name':up,'algorithm':'round-robin','targets':[{'target':f"host.docker.internal:{m['port']}",'weight':100}],'host_header':'127.0.0.1','healthchecks':hc('/health'),'tags':['apigw','mcp',tribe]})
    services.append({'name':m['id'],'host':up,'port':m['port'],'protocol':'http','path':'/mcp','retries':cls['upstream']['retries'],'connect_timeout':cls['upstream']['connectTimeoutMs'],
        'read_timeout':cls['mcpStream']['readTimeoutMs'],'write_timeout':cls['mcpStream']['writeTimeoutMs'],'tags':['apigw','mcp',tribe,product],
        'routes':[{'name':f"r-{m['id']}",'paths':[m['gatewayPath']],'strip_path':True,'methods':['GET','POST','DELETE','OPTIONS'],'protocols':['http'],'request_buffering':True,'response_buffering':False,'preserve_host':False}],
        'plugins':common_route_plugins(cls,True)+[{'name':'acl','config':{'allow':allow,'hide_groups_header':True}},guard(cls),
            {'name':'response-transformer','config':{'add':{'headers':[f"X-NFR-Class:{product_cls_name}",f"X-Product:{product}"]}}}]})
for p in products:
    cls=C[p['nfrClass']]; product_cls_name=p['nfrClass']; tribe=p['workspace']['id']
    svc={'name':f"registry-{p['id']}",'host':'up-catalog','port':8080,'protocol':'http','path':f"/products/{p['id']}.json",'retries':cls['upstream']['retries'],
         'connect_timeout':cls['upstream']['connectTimeoutMs'],'read_timeout':cls['upstream']['readTimeoutMs'],'write_timeout':cls['upstream']['writeTimeoutMs'],'tags':['apigw','registry',tribe,p['id']],
         'routes':[{'name':f"r-registry-{p['id']}",'paths':[f"~/registry/{p['id']}$"],'strip_path':True,'methods':['GET','HEAD','OPTIONS'],'protocols':['http']}],
         'plugins':common_route_plugins(cls,False)+[{'name':'acl','config':{'allow':[f'tribe:{tribe}','role:portal','role:monitor'],'hide_groups_header':True}},
             {'name':'response-transformer','config':{'add':{'headers':[f"X-NFR-Class:{p['nfrClass']}",f"X-Product:{p['id']}"]}}}]}
    if cls['registryCacheSeconds']>0:
        svc['plugins'].append({'name':'proxy-cache','config':{'strategy':'memory','cache_ttl':cls['registryCacheSeconds'],'request_method':['GET','HEAD'],'response_code':[200],'content_type':['application/json','application/json; charset=utf-8'],'cache_control':False}})
    services.append(svc)
    for m in p['mcpServers']: mcp_service(m,cls,[f"squad:{m['id'][4:]}",'role:portal','role:monitor'],p['id'],tribe)
for t in tribes:
    cls=C['standart']; product_cls_name='standart'
    for m in t['sharedMcp']: mcp_service(m,cls,[f"squad:{m['id'][4:]}",'role:portal','role:monitor'],f"tribe-{t['id']}",t['id'])
services.append({'name':'registry-index','host':'up-catalog','port':8080,'protocol':'http','path':'/products/_index.json','tags':['apigw','registry'],
   'routes':[{'name':'r-registry-index','paths':['~/registry/?$'],'strip_path':True,'methods':['GET','HEAD','OPTIONS'],'protocols':['http']}],
   'plugins':common_route_plugins(C['standart'],False)+[{'name':'acl','config':{'allow':[f"tribe:{t['id']}" for t in tribes]+['role:portal','role:monitor'],'hide_groups_header':True}}]})
services.append({'name':'registry-catalog','host':'up-catalog','port':8080,'protocol':'http','path':'/catalog.json','tags':['apigw','registry'],
   'routes':[{'name':'r-registry-catalog','paths':['~/registry/_catalog$'],'strip_path':True,'methods':['GET','HEAD','OPTIONS'],'protocols':['http']}],
   'plugins':common_route_plugins(C['standart'],False)+[{'name':'acl','config':{'allow':['role:portal','role:monitor'],'hide_groups_header':True}}]})
mask='return nil'
glob_plugins=[
 {'name':'correlation-id','config':{'header_name':COMMON['correlationHeader'],'generator':'uuid#counter','echo_downstream':True}},
 {'name':'cors','config':{'origins':COMMON['cors']['origins'],'methods':['GET','HEAD','POST','DELETE','OPTIONS'],'headers':['apikey','content-type','accept','mcp-session-id','mcp-protocol-version','last-event-id',COMMON['correlationHeader']],
  'exposed_headers':[COMMON['correlationHeader'],'mcp-session-id','X-NFR-Class','X-Product','RateLimit-Remaining','RateLimit-Limit'],'credentials':False,'max_age':600}},
 {'name':'ip-restriction','config':{'allow':COMMON['ipAllow'],'status':403,'message':'local access only'}},
 {'name':'prometheus','config':{'status_code_metrics':True,'latency_metrics':True,'bandwidth_metrics':True,'upstream_health_metrics':True,'per_consumer':True}},
 {'name':'file-log','config':{'path':'/var/log/apigw/access.log','reopen':True,'custom_fields_by_lua':{'request.headers.apikey':mask,'request.headers.authorization':mask,'request.headers.cookie':mask,'request.headers.mcp-session-id':mask,'response.headers.set-cookie':mask,'request.querystring':mask,'consumer.keyauth_credentials':mask}}},
 {'name':'request-size-limiting','config':{'allowed_payload_size':4,'size_unit':'megabytes'}},
]
kong={'_format_version':'3.0','_transform':True,'_info':{'select_tags':['apigw']} ,'upstreams':upstreams,'services':services,'consumers':consumers,'plugins':glob_plugins}
del kong['_info']
hdr='# Üretildi: tools/generate.py (Kong Gateway OSS, DB-less). Anahtarlar burada YOK; gerçek dosya gateway/generated/kong.yml (git dışı).\n'
tmpl=dump(kong)
open(f'{REG}/gateway/kong.template.yml','w').write(hdr+tmpl+'\n')
real=re.sub(r'\{\{KEY:([a-z0-9-]+)\}\}',lambda m: keys[m[1]],tmpl)
os.makedirs(f'{REG}/gateway/generated',exist_ok=True)
fn=f'{REG}/gateway/generated/kong.yml'; open(fn,'w').write(hdr.replace('Anahtarlar burada YOK; gerçek dosya gateway/generated/kong.yml (git dışı)','GİZLİ: tüketici anahtarlarını içerir, paylaşmayın')+real+'\n'); os.chmod(fn,0o644)
json.dump(keys,open(kf,'w'),indent=1); os.chmod(kf,0o600)
print(f"catalog: {len(products)} ürün, {cat['totals']}; backstage varlık={len(docs)}; kong: {len(services)} servis, {len(upstreams)} upstream, {len(consumers)} tüketici")

# ---------- README (head + generated product sections + tail)
R=[open(f'{REG}/docs/_readme_head.md').read()]
R.append(md_table([[p['workspace']['name'],p['name'],p['nfrClass'],f"{counts(p)['repositories']} ({counts(p)['repositoriesExisting']} mevcut)",counts(p)['apis'],counts(p)['integrations'],counts(p)['mcpServers']] for p in products],
                  ['Tribe','Ürün','NFR','Repo','API','Entegrasyon','MCP']))
R.append(f"\nToplam: {cat['totals']['products']} ürün, {cat['totals']['apis']} API, {cat['totals']['integrations']} entegrasyon noktası, {cat['totals']['mcpServers']} MCP sunucusu (5'i tribe CI/CD ajanı).\n")
R.append("\n## Ürün başına üç liste\n")
for p in products:
    c=counts(p); R.append(f"\n### {p['name']} ({p['workspace']['name']})\n")
    R.append(f"Sahip: {', '.join(p['owner']['squads'])} squad · NFR: {p['nfrClass']} · Kaneo: {', '.join(x['ticket'] for x in p['kaneo']['productCards']+p['kaneo']['domainCards']) or 'unknown'} · Ayrıntı: [docs/products/{p['id']}.md](docs/products/{p['id']}.md)\n")
    byrepo=collections.OrderedDict()
    for a in p['apis']: byrepo.setdefault(a['repo'],[]).append(a)
    R.append("\n**API'ler:** "+("; ".join(f"`{r}`: "+", ".join(f"{k} {v}" for k,v in collections.Counter(a['type'] for a in L).items())+(" ("+", ".join(sorted({a['name'] for a in L if a.get('name')}))[:180]+")" if any(a.get('name') for a in L) else "") for r,L in byrepo.items()) or "bulunamadı (unknown)")+"\n")
    gi=collections.OrderedDict()
    for x in p['integrations']: gi.setdefault(x['kind'],[]).append(x['target'])
    names={'platform-dependency':'platform bağımlılığı','external-system':'dış sistem','event-channel':'olay kanalı','product-dependency':'başka ürün'}
    R.append("\n**Entegrasyonlar:** "+("; ".join(f"{names[k]} ({len(v)}): "+", ".join(sorted(set(v))[:12])+(" …" if len(set(v))>12 else "") for k,v in gi.items()) or "bulunamadı (unknown)")+"\n")
    R.append("\n**MCP:** "+"; ".join(f"`{m['name']}` port {m['port']}, gateway `{m['gatewayPath']}`, {m['server']} {m['version']}, {len(m['tools'])} araç" for m in p['mcpServers'])+"\n")
R.append("\n### Tribe ortak MCP sunucuları\n")
for t in tribes: R.append(f"- {t['name']}: "+"; ".join(f"`{m['name']}` port {m['port']}, gateway `{m['gatewayPath']}`, {len(m['tools'])} araç" for m in t['sharedMcp'])+(f" · ürüne bağlanamayan Kaneo kartları: {', '.join(c['ticket'] for c in t['unplacedKaneoCards'])}" if t['unplacedKaneoCards'] else "")+"\n")
R.append("\n## Ürünler arası bağımlılık grafiği\n\n"+open(f'{REG}/docs/dependency-graph.md').read().split('\n',1)[1])
R.append(open(f'{REG}/docs/_readme_tail.md').read())
open(f'{REG}/README.md','w').write('\n'.join(R))
