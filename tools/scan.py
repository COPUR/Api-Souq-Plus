#!/usr/bin/env python3
"""Read-only repo scanner: API specs, code routes, events, integrations. Never records secret values
(only file paths, hostnames, dependency names). Output: tools/.cache-kaneo/scan.json"""
import os, re, json, csv, subprocess, glob, sys
HOME=os.path.expanduser('~'); REG=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOTS=[f'{REG}/.scan-cache',f'{HOME}/Documents/GitHub',HOME,f'{HOME}/IdeaProjects',f'{HOME}/Developer',f'{HOME}/code',f'{HOME}/Desktop']
SKIP={'.git','node_modules','target','build','dist','vendor','.gradle','.idea','.venv','venv','__pycache__','.next','coverage','out','site-packages','.terraform'}
TEXT=('.java','.kt','.ts','.js','.mjs','.py','.go','.yaml','.yml','.json','.proto','.graphql','.gql','.xml','.gradle','.kts','.toml','.properties','.env.example','.tf','.cs','.rs')
def locate(repo):
    for r in ROOTS:
        p=os.path.join(r,repo)
        if os.path.isdir(os.path.join(p,'.git')): return p
def sh(*a,cwd=None):
    try: return subprocess.run(a,cwd=cwd,capture_output=True,text=True,timeout=20).stdout.strip()
    except Exception: return ''
R_SPRING_CLS=re.compile(r'@RequestMapping\(\s*(?:value\s*=\s*|path\s*=\s*)?\{?\s*"([^"]*)"')
R_SPRING=re.compile(r'@(Get|Post|Put|Delete|Patch|Request)Mapping\(\s*(?:value\s*=\s*|path\s*=\s*)?\{?\s*"([^"]*)"')
R_SPRING_BARE=re.compile(r'@(Get|Post|Put|Delete|Patch)Mapping\s*(?:\(\s*\))?\s*$',re.M)
R_FUNC=re.compile(r'\.(GET|POST|PUT|DELETE|PATCH)\(\s*"(/[^"]*)"')
R_JAXRS=re.compile(r'@(GET|POST|PUT|DELETE|PATCH)\b[\s\S]{0,80}?@Path\(\s*"([^"]*)"')
R_JS=re.compile(r'\b(?:app|router|server|fastify|r|api|route)\.(get|post|put|delete|patch)\(\s*[\'"`](/[^\'"`]*)[\'"`]')
R_PY=re.compile(r'@(?:app|router|api|bp|blueprint)\.(get|post|put|delete|patch|route)\(\s*[\'"](/[^\'"]*)[\'"]')
R_GO=re.compile(r'\.(GET|POST|PUT|DELETE|PATCH|HandleFunc|Handle)\(\s*"(/[^"]*)"')
R_KAFKA=re.compile(r'@KafkaListener\([^)]*topics\s*=\s*\{?\s*"([^"]+)"')
R_TOPIC=re.compile(r'(?:topic|TOPIC)[A-Za-z_]*\s*[:=]\s*[\'"]([a-z0-9][a-z0-9._-]{3,80})[\'"]')
R_URL=re.compile(r'https?://([a-zA-Z0-9.-]+\.[a-z]{2,})(?::\d+)?')
R_GRPC=re.compile(r'^\s*service\s+(\w+)\s*\{',re.M); R_RPC=re.compile(r'^\s*rpc\s+(\w+)',re.M)
DEPS={ # name -> (category, direction, protocol, regex on build/dep files and compose)
 'PostgreSQL':('database','outbound','postgresql',r'postgresql|\bpg\b"|psycopg|r2dbc-postgres|"pg"|lib/pq|pgx'),
 'MongoDB':('database','outbound','mongodb',r'mongodb|mongoose|spring-boot-starter-data-mongodb|pymongo|mongo-driver'),
 'Redis':('cache','outbound','redis',r'\bredis\b|lettuce|jedis|ioredis'),
 'Kafka':('messaging','both','kafka',r'\bkafka\b|kafkajs|confluent'),
 'RabbitMQ/AMQP':('messaging','both','amqp',r'rabbitmq|\bamqp\b|spring-boot-starter-amqp'),
 'NATS':('messaging','both','nats',r'\bnats\b'),
 'Keycloak/OIDC':('identity','outbound','oidc',r'keycloak|oauth2-resource-server|spring-boot-starter-oauth2|openid|oidc'),
 'Temporal':('workflow','outbound','grpc',r'io\.temporal|temporalio|@temporalio'),
 'Camunda/Zeebe':('workflow','outbound','grpc',r'camunda|zeebe'),
 'Elasticsearch/OpenSearch':('search','outbound','http',r'elasticsearch|opensearch'),
 'AWS (S3/Lambda/SDK)':('cloud','outbound','https',r'aws-sdk|software\.amazon\.awssdk|boto3|aws-lambda|@aws-sdk'),
 'Stripe':('payment','outbound','https',r'\bstripe\b'),
 'OpenAI':('ai-llm','outbound','https',r'\bopenai\b'),
 'Anthropic':('ai-llm','outbound','https',r'anthropic'),
 'Google Gemini/Vertex':('ai-llm','outbound','https',r'google-genai|generativeai|vertexai|@google/genai|gemini'),
 'Ollama':('ai-llm','outbound','http',r'ollama'),
 'Spring AI/LangChain':('ai-llm','outbound','https',r'spring-ai|langchain'),
 'Email/SMTP':('notification','outbound','smtp',r'spring-boot-starter-mail|nodemailer|sendgrid|smtplib'),
 'Telegram/Slack/Twilio':('notification','outbound','https',r'telegram|slack-sdk|@slack/|twilio'),
 'Apicurio/Schema registry':('messaging','outbound','http',r'apicurio|schema-registry'),
 'Prometheus/OpenTelemetry':('observability','outbound','http',r'micrometer|opentelemetry|prometheus'),
 'MCP SDK':('mcp','both','mcp',r'modelcontextprotocol|mcp-server|fastmcp|spring-ai-mcp'),
 'Vault':('secrets','outbound','https',r'spring-cloud-vault|hashicorp/vault|\bhvac\b'),
 'OCPI/OCPP':('external-protocol','both','https',r'\bocpi\b|\bocpp\b'),
}
BUILDF=('pom.xml','build.gradle','build.gradle.kts','package.json','go.mod','requirements.txt','pyproject.toml','docker-compose.yml','docker-compose.yaml','compose.yml','compose.yaml','Cargo.toml','application.yml','application.yaml','application.properties')
IGN_HOST=re.compile(r'(localhost|example\.(com|org)|github\.com|githubusercontent|w3\.org|schema|apache\.org|maven|npmjs|spring\.io|swagger\.io|openapis\.org|json-schema|mermaid|shields\.io|googleapis\.com/css|fonts\.|creativecommons|opensource\.org|xmlns|jsonschema|docs\.|readthedocs|wikipedia|youtube|medium\.com|stackoverflow|mozilla|gstatic|w3schools|asyncapi\.com|pypi\.org|golang\.org|go\.dev|gnu\.org|sonatype|jfrog|gradle\.org|nodejs\.org|docker\.com|docker\.io|kubernetes\.io|k8s\.io|helm\.sh|hashicorp\.com|terraform\.io|python\.org|microsoft\.com/schemas|purl\.org|eclipse\.org|jcp\.org|oracle\.com|java\.com|ietf\.org|rfc-editor|semver|keepachangelog|conventionalcommits|img\.|cdn\.|unpkg|jsdelivr|cloudflare\.com/ajax|test\.|\.test$|\.local$|\.internal$|\.svc$|\.cluster)',re.I)
def scan(repo):
    p=locate(repo); out={'repo':repo,'path':p,'sha':None,'apis':[],'events':[],'integrations':{},'external_hosts':{},'files_scanned':0}
    if not p: out['status']='not-found-locally'; return out
    out['sha']=sh('git','rev-parse','--short','HEAD',cwd=p); out['branch']=sh('git','rev-parse','--abbrev-ref','HEAD',cwd=p)
    out['source']='scan-cache (shallow clone)' if '.scan-cache' in p else 'yerel kopya'
    seen=set()
    def api(kind,name,path,f,method=None,extra=None):
        k=(kind,method,path,name)
        if k in seen or len(out['apis'])>400: return
        seen.add(k); out['apis'].append({k2:v for k2,v in {'type':kind,'method':method,'path':path,'name':name,'file':os.path.relpath(f,p),**(extra or {})}.items() if v})
    for dp,dn,fn in os.walk(p):
        dn[:]=[d for d in dn if d not in SKIP and not d.startswith('.')]
        rel=os.path.relpath(dp,p)
        if '/test' in '/'+rel or rel.startswith('test') or '/src/test' in dp: continue
        for f in fn:
            fp=os.path.join(dp,f); low=f.lower()
            if not (low.endswith(TEXT) or low in BUILDF): continue
            try:
                if os.path.getsize(fp)>800_000: continue
                s=open(fp,encoding='utf-8',errors='ignore').read()
            except Exception: continue
            out['files_scanned']+=1
            if low.endswith(('.yaml','.yml','.json')):
                head=s[:3000]
                if re.search(r'^\s*"?(openapi|swagger)"?\s*:\s*"?[23]',head,re.M):
                    title=(re.search(r'title"?\s*:\s*"?([^"\n]+)',head) or [None,None])[1]
                    ver=(re.search(r'^\s*"?version"?\s*:\s*"?([^"\n,]+)',head,re.M) or [None,None])[1]
                    np=len(re.findall(r'^\s{2}"?/[^\s:]*"?\s*:',s,re.M))
                    api('openapi',(title or f).strip().strip('"\''),None,fp,extra={'spec':os.path.relpath(fp,p),'version':(ver or '').strip(),'paths':np})
                elif re.search(r'^\s*"?asyncapi"?\s*:',head,re.M):
                    title=(re.search(r'title"?\s*:\s*"?([^"\n]+)',head) or [None,None])[1]
                    ch=re.findall(r'^\s{2}"?([a-zA-Z0-9][\w./{}-]+)"?\s*:\s*$',s.split('channels:',1)[1] if 'channels:' in s else '',re.M)[:30]
                    api('asyncapi',(title or f).strip().strip('"\''),None,fp,extra={'spec':os.path.relpath(fp,p),'channels':len(ch)})
                    for c in ch: out['events'].append({'channel':c,'file':os.path.relpath(fp,p),'source':'asyncapi'})
            if low.endswith('.proto'):
                for svc in R_GRPC.findall(s): api('grpc',svc,None,fp,extra={'rpcs':len(R_RPC.findall(s))})
            if low.endswith(('.graphql','.gql')) and 'type Query' in s: api('graphql',f,None,fp)
            if low.endswith(('.java','.kt')):
                base=(R_SPRING_CLS.search(s) or [None,''])[1]
                for m,pth in R_SPRING.findall(s):
                    if m=='Request' and pth==base: continue
                    api('rest',None,(base.rstrip('/')+'/'+pth.lstrip('/')) if base else pth,fp,method=m.upper() if m!='Request' else 'ANY')
                if base and R_SPRING_BARE.search(s):
                    for m in re.findall(r'@(Get|Post|Put|Delete|Patch)Mapping\s*(?:\(\s*\))?\s*$',s,re.M): api('rest',None,base,fp,method=m.upper())
                for m,pth in R_JAXRS.findall(s): api('rest',None,pth,fp,method=m)
                if 'RouterFunction' in s or 'coRouter' in s or 'routing {' in s:
                    for m,pth in R_FUNC.findall(s): api('rest',None,pth,fp,method=m)
                for t in R_KAFKA.findall(s): out['events'].append({'channel':t,'file':os.path.relpath(fp,p),'source':'kafka-listener','direction':'inbound'})
            if low.endswith(('.ts','.js','.mjs')):
                for m,pth in R_JS.findall(s): api('rest',None,pth,fp,method=m.upper())
            if low.endswith('.py'):
                for m,pth in R_PY.findall(s): api('rest',None,pth,fp,method=m.upper() if m!='route' else 'ANY')
            if low.endswith('.go'):
                for m,pth in R_GO.findall(s): api('rest',None,pth,fp,method=m if m.isupper() else 'ANY')
            if low.endswith(('.java','.kt','.ts','.js','.py','.go','.yml','.yaml','.properties')):
                for t in R_TOPIC.findall(s)[:20]:
                    if '.' in t or '-' in t: out['events'].append({'channel':t,'file':os.path.relpath(fp,p),'source':'code-topic'})
            if low in BUILDF or low.endswith(('.gradle','.kts')):
                for name,(cat,dirn,proto,rx) in DEPS.items():
                    if re.search(rx,s,re.I): out['integrations'].setdefault(name,{'category':cat,'direction':dirn,'protocol':proto,'evidence':[]})['evidence'].append(os.path.relpath(fp,p))
            if low.endswith(('.yml','.yaml','.properties','.ts','.js','.py','.go','.java','.kt')) and not low.endswith(('.md',)):
                for h in R_URL.findall(s):
                    if not IGN_HOST.search(h) and len(out['external_hosts'])<40: out['external_hosts'].setdefault(h.lower(),os.path.relpath(fp,p))
    # dedupe events
    ev={}; [ev.setdefault(e['channel'],e) for e in out['events']]; out['events']=list(ev.values())[:150]
    for v in out['integrations'].values(): v['evidence']=sorted(set(v['evidence']))[:5]
    out['status']='scanned'; return out
if __name__=='__main__':
    repos=json.load(open(sys.argv[1])); res={}
    for r in repos: res[r]=scan(r); print(r, res[r]['status'], len(res[r]['apis']), len(res[r]['events']), len(res[r]['integrations']), file=sys.stderr)
    json.dump(res,open(f'{REG}/tools/.cache-kaneo/scan.json','w'),indent=1)
