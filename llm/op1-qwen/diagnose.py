"""Exploratory prompt ablation on saved OP1 observations, no new MMA claims."""
import json,time,urllib.request
from pathlib import Path
base=Path(__file__).resolve().parent/'20261203-182036'
out=base/('diagnose-'+time.strftime('%H%M%S'))
out.mkdir()
print(out,flush=True)
def load(name):
    return json.loads((base/(name+'.json')).read_text(encoding='utf8'))
body=load('revision-182159-prompt')
old=load('final')['response']
before,after=body['prompt'].split(old)
guide="""For each frame independently report YES or NO. First compute the five M traces from the axis dictionary. Keys are n=2m, values are f_M(n). For each k sum n=-k,-k+2,...,k. Values outside the table are zero. Explain the extension to all k. Then subtract the T traces at k=1 and k=3. Answer in German under 180 words."""
draft=load('draft-prompt')['prompt'].split('Give a tentative')[0]
for name,p in [('without',before+after),('with',before+old+after),('structured_with',before+old+guide),('structured_without',before+guide),('separate',draft.split(', {"frame": "T"')[0]+']\nConsider M only. Does its axis witness work? Give its values, verify and justify. Under 120 words.')]:
    payload=dict(body,prompt=p)
    req=urllib.request.Request('http://127.0.0.1:11434/api/generate',json.dumps(payload).encode(),{'Content-Type':'application/json'})
    with urllib.request.urlopen(req,timeout=300) as f: r=json.load(f)
    (out/(name+'.json')).write_text(json.dumps(dict(request=payload,response=r),ensure_ascii=False,indent=2),encoding='utf8')
    print(name,r['done_reason'],r['prompt_eval_count'],r['eval_count'],flush=True)
