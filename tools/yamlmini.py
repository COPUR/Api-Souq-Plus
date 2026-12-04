"""Minimal YAML emitter (no external deps). Strings are always JSON-quoted when needed."""
import json, re
SAFE=re.compile(r'^[A-Za-z0-9_./@:+-][A-Za-z0-9 _./@:+()-]*$')
RES={'true','false','null','yes','no','on','off','~',''}
def s(v):
    if v is None: return 'null'
    if isinstance(v,bool): return 'true' if v else 'false'
    if isinstance(v,(int,float)): return str(v)
    v=str(v)
    if SAFE.match(v) and v.lower() not in RES and not re.match(r'^[-+]?\d',v) and ': ' not in v and not v.endswith(':') and not v.startswith(('-','@')): return v
    return json.dumps(v,ensure_ascii=False)
def dump(o,ind=0):
    p='  '*ind; out=[]
    if isinstance(o,dict):
        if not o: return p+'{}'
        for k,v in o.items():
            if isinstance(v,(dict,list)) and v:
                out.append(f'{p}{s(k)}:'); out.append(dump(v,ind+1))
            elif isinstance(v,str) and '\n' in v:
                out.append(f'{p}{s(k)}: |-'); out+= [('  '*(ind+1))+l for l in v.split('\n')]
            else: out.append(f'{p}{s(k)}: {s(v) if not isinstance(v,(dict,list)) else ("{}" if isinstance(v,dict) else "[]")}')
    elif isinstance(o,list):
        if not o: return p+'[]'
        for v in o:
            if isinstance(v,(dict,list)) and v:
                sub=dump(v,ind+1).split('\n'); out.append(f'{p}- '+sub[0].lstrip()); out+=sub[1:]
            elif isinstance(v,str) and '\n' in v:
                out.append(f'{p}- |-'); out+= [('  '*(ind+1))+l for l in v.split('\n')]
            else: out.append(f'{p}- {s(v)}')
    else: out.append(p+s(o))
    return '\n'.join(out)
def dump_all(docs): return '\n---\n'.join(dump(d) for d in docs)+'\n'
