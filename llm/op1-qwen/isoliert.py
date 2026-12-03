from pathlib import Path
from fractions import Fraction
import json,urllib.request
base=Path(__file__).resolve().parent/'20261203-182036'
out=base/'diagnose-182357'
body=json.loads((base/'revision-182159-prompt.json').read_text(encoding='utf8'))
axis=json.loads((base/'step1-mma.json').read_text(encoding='utf8'))['receipt']['result']['readout']['axis']
rows=[]
for k in range(1,6):
    terms=[Fraction(axis[str(i)]) for i in range(-k,k+1,2)]
    rows.append(f'k={k}: '+ ' + '.join(map(str,terms))+' = '+str(sum(terms)))
for name,p in [('M','Target trace 2 for each k=1 through 5. One fixed f(n) gives these verified sector sums:\n'+'\n'.join(rows)+'\nDoes this f meet the target on this finite range?'),('T','A single f(n)>=0 must obey f(-1)+f(1)=2 and f(-3)+f(-1)+f(1)+f(3)=0. Subtract the first equation from the second. Can such an f exist?')]:
    body['prompt']=p+' Answer yes or no and justify in under 65 words.'
    req=urllib.request.Request('http://127.0.0.1:11434/api/generate',json.dumps(body).encode(),{'Content-Type':'application/json'})
    with urllib.request.urlopen(req,timeout=240) as f: r=json.load(f)
    (out/(name+'.json')).write_text(json.dumps(dict(request=body,response=r),indent=2),encoding='utf8')
    print(name,r['done_reason'],r['response'])
