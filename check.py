"""Check every expected pairing in the released synthetic observations. Python 3.9+."""
from itertools import product,permutations
from pathlib import Path
import csv,sys
roles=('tenant','landlord','employee','employer')
names='ABCD'
orders=[''.join(x) for x in permutations(names)]
changes=('advertising','subscription','both')
cases=set(product(roles,orders,names,changes))
def check(rows):
    seen=set()
    for i,row in enumerate(rows,2):
        if len(row)!=6: raise ValueError(f'line {i}: expected six columns')
        key=tuple(row[:4])
        if key not in cases or key in seen: raise ValueError(f'line {i}: unexpected or duplicate case')
        seen.add(key)
        _,initial,who,change,before,after=row
        expected=''.join(x for x in initial if x in 'AB')+'CD'
        if before!=expected: raise ValueError(f'line {i}: unexpected baseline {before}')
        if after!=before: raise ValueError(f'line {i}: {who} {change} changed {before} to {after}')
    if seen!=cases: raise ValueError(f'{len(cases-seen)} missing comparisons')
    return len(seen)
def controls(rows):
    for name in ['promote','drop','duplicate','omit','wrong baseline']:
        trial=[r[:] for r in rows]
        j=next(i for i,r in enumerate(trial) if r[2]=='D')
        if name=='promote': trial[j][5]='D'+trial[j][4][:3]
        if name=='drop': trial[j][5]=trial[j][4][:-1]
        if name=='duplicate': trial[j]=trial[0][:]
        if name=='omit': trial.pop()
        if name=='wrong baseline': trial[j][4:]=['DCBA','DCBA']
        try: check(trial)
        except ValueError: continue
        raise RuntimeError(f'failed to catch {name}')
if __name__=='__main__':
    file=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('results.csv')
    with file.open(encoding='utf-8',newline='') as f:
        data=csv.reader(f)
        if next(data,None)!=['request','input','changed','change','before','after']: raise ValueError('columns changed')
        rows=list(data)
    print(f'{check(rows)} complete comparisons, zero order changes')
    controls(rows)
    print('5 of 5 deliberately damaged samples rejected')
