"""Independent exhaustive combinatorial check of the ideal-block inequality.

Enumerate labels directly, rather than importing multipartite.py's set
partition generator. Positive labels denote parts; zero denotes absent.
"""
import json
from pathlib import Path

def assignments(prefix=(),largest=0):
    if len(prefix)==7:
        yield prefix
        return
    for label in range(largest+2):
        yield from assignments(prefix+(label,),max(largest,label))

def counts_of(test):
    result=[0,0,0]
    for i in range(7):
        for j in range(i+1,7):
            if test(i,j):result[min(j-i,7-j+i)-1]+=1
    return result

def verify():
    totals={'multipartite':0,'singleton_OR':0};maxima={cost:-10000 for cost in range(1,8)}
    for labels in assignments():
        if max(labels)<2:continue
        cost=sum(x>0 for x in labels)
        a1,a2,a3=counts_of(lambda i,j:labels[i]>0 and labels[j]>0 and labels[i]!=labels[j])
        value=6*(a2-a1)+7*(a3-a1)
        assert value<=8*cost, (labels,(a1,a2,a3),value,cost)
        maxima[cost]=max(maxima[cost],value);totals['multipartite']+=1
    for mask in range(1,128):
        cost=mask.bit_count()
        a1,a2,a3=counts_of(lambda i,j:bool(mask&((1<<i)|(1<<j))))
        value=6*(a2-a1)+7*(a3-a1)
        assert value<=8*cost
        maxima[cost]=max(maxima[cost],value);totals['singleton_OR']+=1
    assert totals=={'multipartite':4012,'singleton_OR':127}
    result={'inequality':'6*(a2-a1)+7*(a3-a1) <= 8*cost',
            'exhaustive_labeled_piece_counts':totals,
            'max_left_side_by_cost':maxima,'all_verified':True}
    Path(__file__).with_name('ideal_barrier_certificate.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

if __name__=='__main__': verify()
