"""Local OP1 exploration. Only spin READOUT is executable. No model-generated code."""
import json, sys, time, subprocess, urllib.request
from pathlib import Path
here=Path(__file__).resolve().parent
root=here.parents[1]
sys.path.insert(0,str(root))
from qam.tools import readout_db as mma
from scripts.qsc_audit.tensor_grammar_check import digest
resume=sys.argv[1:]==['--review-last']
out=max(p.parent for p in here.glob('*/final.json')) if resume else here/time.strftime('%Y%m%d-%H%M%S')
if not resume: out.mkdir()
def save(name,x):
    (out/(name+'.json')).write_text(json.dumps(x,indent=2,ensure_ascii=False),encoding='utf8')
def read(path):
    return json.loads((root/path).read_text(encoding='utf8'))
dbpath=here/'pilot.sqlite3'
db=mma.connect(dbpath)
template=read('qam/examples/spin_readout_mml.json')
ctx=read('scripts/qsc_audit/examples/framework_context.json')
trace=mma.premise_trace(db,template['premises'])
if trace['missing']:
    mma.rebuild_index(db,[root/'qam',root/'notes/research'])
    trace=mma.premise_trace(db,template['premises'])
if trace['missing']: raise ValueError(trace)
if not resume: save('source',dict(trace=trace,commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=root,text=True).strip()))
print(out,flush=True)
def ask(name,prompt,fields=None):
    body=dict(model='qwen3-coder:30b',prompt=prompt,stream=False,keep_alive='2m',
              options=dict(temperature=0,num_ctx=4096,num_predict=1200))
    if fields:
        body['format']=dict(type='object',properties={k:dict(type=v) for k,v in fields.items()},required=list(fields),additionalProperties=False)
    save(name+'-prompt',body)
    req=urllib.request.Request('http://127.0.0.1:11434/api/generate',json.dumps(body).encode(),{'Content-Type':'application/json'})
    with urllib.request.urlopen(req,timeout=300) as f: r=json.load(f)
    save(name,r)
    print(name,r['done_reason'],r['eval_count'],flush=True)
    if r['done_reason']!='stop': raise ValueError('Incomplete response')
    return json.loads(r['response']) if fields else r['response']
goal="""OP1, inverse problem. One copy of each spin j, k=2j=1,2,... . The stipulated traces of effects 0<=E<=I are M: 2 on each sector, T: 2 only at k=1 and zero otherwise. Can a sector-independent diagonal function f(2m) per frame give these traces? Do they force extremal states? Can spin alone derive the frame asymmetry? Distinguish existence, uniqueness and a postulate. The premise countrule is an input with status reading."""
history=[]
def correction():
    evidence=[]
    for path in sorted(out.glob('step*-mma.json')):
        r=json.loads(path.read_text(encoding='utf8'))['receipt']
        if digest({k:v for k,v in r.items() if k!='receipt_hash'})!=r['receipt_hash']: raise ValueError('digest')
        if r['mma_status']=='continue':
            evidence.append([r['result']['identity']['frame'],r['result']['readout']])
    previous=json.loads((out/'final.json').read_text(encoding='utf8'))['response']
    feedback="""Check your answer against the actual axis and obstruction fields separately. A function f_M may vary with 2m but must be the same across k. A distinct f_T is permitted. Extract M's actual witness, generalize by parity, compare it to the extremal pair at k=3. Subtract T's trace equations at k=1 and 3 using nonnegativity. State what this does and does not exclude. No speculation. German, under 300 words."""
    key='revision-'+time.strftime('%H%M%S')
    result=ask(key,goal+json.dumps(evidence)+previous+feedback)
    (out/(key+'.md')).write_text(result,encoding='utf8')
    print(result)
if resume:
    correction()
    sys.exit()
seen=set()
for i in range(6):
    name=f'step{i+1}'
    a=ask(name,goal+"""\nChoose one next MML READOUT for op1.spin-counting-effects. Give frame M or T and integer max_twice_spin from 1 to 8, plus rationale. Probe both frames through at least k=3. React to previous receipts or validation errors. Never repeat a successful pair. The host binds the premise and recipe. History: """+json.dumps(history),
          dict(frame='string',max_twice_spin='integer',rationale='string'))
    frame,k=a['frame'],a['max_twice_spin']
    if frame not in ('M','T') or type(k)!=int or not 1<=k<=8 or (frame,k) in seen:
        history.append([a,'Invalid or duplicate, choose a different allowed pair.'])
        continue
    request={**template,'id':f'op1_{frame}_{k}','arguments':{**template['arguments'],'frame':frame,'max_twice_spin':k}}
    receipt=mma.execute_mml(db,ctx,request)
    h=receipt['receipt_hash']
    save(name+'-mma',dict(request=request,receipt=receipt))
    if digest({key:v for key,v in receipt.items() if key!='receipt_hash'})!=h: raise ValueError('digest')
    check=subprocess.run([sys.executable,'-m','qam.tools.readout_db','--db',str(dbpath),'receipt',h,'--trace','--replay'],cwd=root,capture_output=True,text=True)
    (out/(name+'-replay.txt')).write_text(check.stdout+check.stderr,encoding='utf8')
    check.check_returncode()
    status=receipt['mma_status']
    print(frame,k,status,h[:12],flush=True)
    history.append(dict(frame=frame,k=k,status=status,readout=receipt['result'].get('readout'),obligations=receipt['obligations'],errors=receipt['errors']))
    if status=='continue': seen.add((frame,k))
    if {f for f,n in seen if n>=3}=={'M','T'}: break
else: raise ValueError('No complete evidence')
data=goal+'\nVerified MMA observations: '+json.dumps(history)
draft=ask('draft',data+'\nGive a tentative proof, a physical interpretation and one proposed route to derive the rule. Under 300 words.')
review=ask('critique',data+'\nAudit this draft adversarially. Test small spins explicitly. Identify invalid steps and missing hypotheses. Under 200 words.\n'+draft)
answer=ask('final',data+'\nDraft: '+draft+'\nReview: '+review+'\nCorrect the draft. In German give a concrete proof, corrected mistakes, remaining assumptions. Under 350 words.')
(out/'Ergebnis.md').write_text(answer,encoding='utf8')
print(answer)
correction()
