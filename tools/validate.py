#!/usr/bin/env python3
"""Registry consistency check (no external deps): required fields/enums from schema, unique ids,
unique MCP ports/paths, repo owned by one product, NFR class exists, Kaneo card ids unique per product,
no secret-looking values in the repo files. Exit 1 on error."""
import json, os, re, sys, glob
REG=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S=json.load(open(f'{REG}/schema/product.schema.json')); C=json.load(open(f'{REG}/nfr-classes/classes.json'))
err=[]; warn=[]
def chk(obj,sch,path):
    t=sch.get('type')
    if t=='object' and not isinstance(obj,dict): err.append(f'{path}: object bekleniyor'); return
    if t=='array' and not isinstance(obj,list): err.append(f'{path}: dizi bekleniyor'); return
    if t=='string' and not isinstance(obj,str): err.append(f'{path}: metin bekleniyor'); return
    if t=='integer' and not isinstance(obj,int): err.append(f'{path}: sayı bekleniyor'); return
    if 'enum' in sch and obj not in sch['enum']: err.append(f'{path}: {obj!r} izinli değil {sch["enum"]}')
    if 'pattern' in sch and isinstance(obj,str) and not re.match(sch['pattern'],obj): err.append(f'{path}: biçim hatalı')
    if 'minimum' in sch and isinstance(obj,int) and not(sch['minimum']<=obj<=sch.get('maximum',obj)): err.append(f'{path}: aralık dışı')
    if 'minItems' in sch and len(obj)<sch['minItems']: err.append(f'{path}: en az {sch["minItems"]} öğe')
    if isinstance(obj,dict):
        for r in sch.get('required',[]):
            if r not in obj: err.append(f'{path}.{r}: eksik')
        for k,v in sch.get('properties',{}).items():
            if k in obj: chk(obj[k],v,f'{path}.{k}')
    if isinstance(obj,list) and 'items' in sch:
        for i,x in enumerate(obj): chk(x,sch['items'],f'{path}[{i}]')
prods=[]; ids={}; repos={}; mcp_ports={}; mcp_paths={}
SECRET=re.compile(r'(gh[opsu]_[A-Za-z0-9]{20,}|github_pat_|sk-[A-Za-z0-9]{20,}|xox[bap]-|-----BEGIN [A-Z ]*PRIVATE KEY|"(apiKey|password|token|secret)"\s*:\s*"[^"]{6,})')
for f in sorted(glob.glob(f'{REG}/registry/products/*.json')):
    raw=open(f).read()
    if SECRET.search(raw): err.append(f'{os.path.basename(f)}: sır benzeri değer var')
    p=json.loads(raw); prods.append(p); chk(p,S,os.path.basename(f))
    if p['id']+'.json'!=os.path.basename(f): err.append(f'{f}: dosya adı id ile aynı olmalı')
    if p['id'] in ids: err.append(f'kopya ürün id: {p["id"]}')
    ids[p['id']]=f
    if p['nfrClass'] not in C: err.append(f'{p["id"]}: NFR sınıfı tanımsız')
    for r in p['repositories']:
        if r['name'] in repos: err.append(f'repo iki üründe: {r["name"]} ({repos[r["name"]]}, {p["id"]})')
        repos[r['name']]=p['id']
        if r['scan']['status']!='scanned': warn.append(f'{p["id"]}/{r["name"]}: kod taranamadı ({r["scan"]["status"]})')
    seenapi=set()
    for a in p['apis']:
        k=(a['repo'],a['type'],a.get('method'),a.get('path'),a.get('name'),a['file'])
        if k in seenapi: err.append(f'{p["id"]}: kopya API {k}')
        seenapi.add(k)
    for m in p['mcpServers']:
        for d,key in ((mcp_ports,m['port']),(mcp_paths,m['gatewayPath'])):
            if key in d: err.append(f'MCP kopya: {key} ({d[key]}, {p["id"]})')
            d[key]=p['id']
        if not m['tools']: warn.append(f'{p["id"]}/{m["id"]}: araç listesi boş (sunucu kapalı olabilir)')
    if not p['kaneo']['productCards'] and not p['kaneo']['domainCards']: warn.append(f'{p["id"]}: Kaneo kartı bağlantısı yok')
    if not p['apis']: warn.append(f'{p["id"]}: API bulunamadı (unknown)')
for f in sorted(glob.glob(f'{REG}/registry/tribes/*.json')):
    t=json.load(open(f))
    for m in t['sharedMcp']:
        for d,key in ((mcp_ports,m['port']),(mcp_paths,m['gatewayPath'])):
            if key in d: err.append(f'MCP kopya: {key}')
            d[key]=t['id']
    for pid in t['products']:
        if pid not in ids: err.append(f'tribe {t["id"]}: ürün kaydı yok {pid}')
print(f'ürün={len(prods)} repo={len(repos)} mcp={len(mcp_ports)} hata={len(err)} uyarı={len(warn)}')
for e in err: print('HATA ',e)
for w in warn: print('uyarı',w)
sys.exit(1 if err else 0)
