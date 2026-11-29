"""Targeted two-stage AK designs involving the first auxiliary, bounded search."""
from pathlib import Path
import argparse,json,time
from joint_ak import solve

def designs():
    first=[43,212];groups=[1,3,5,9,11,15,21,23,27,31,43,47,55,63,84,127,128,171,212]
    result=[]
    for a in groups:
        for b in [43,84,128,171,212]:
            left=256|a
            if left&b==b:continue
            result.append([first,[left,b]])
    for a in [43,84,171,212]:
        for b in [1,3,5,9,21,43,84,128]:
            right=256|b
            if a&right==a:continue
            result.append([first,[a,right]])
    return result

def main(seconds,limit):
    folder=Path(__file__).with_name('iterated');folder.mkdir(exist_ok=True);index=folder/'index.json'
    data={'description':__doc__,'records':[]}
    if index.exists():data=json.loads(index.read_text())
    cases=designs();data['candidate_designs']=len(cases);done={json.dumps(d['pairs']) for d in data['records']};start=time.monotonic()
    for i,pairs in enumerate(cases):
        if json.dumps(pairs) in done:continue
        if time.monotonic()-start>=seconds:break
        output=folder/f'case_{i:03d}.json';record=solve(pairs,output,limit)
        data['records'].append({'pairs':pairs,'file':output.name,'status':record['status'],'exact':record['exact']})
        index.write_text(json.dumps(data,indent=2)+'\n')
        if record['status']==2:
            print('Candidate fixed-point obstruction. Running free-base model.',flush=True)
            solve(pairs,folder/f'case_{i:03d}_free.json',max(30,limit),free_base=True);break
    print(f'Completed{len(data["records"])}/{len(cases)}iterated designs,elapsed{time.monotonic()-start:.1f}s',flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--seconds',type=float,default=180);p.add_argument('--limit',type=float,default=8)
    a=p.parse_args();main(a.seconds,a.limit)
