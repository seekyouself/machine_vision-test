"""apply.py room...: put plan/cams_<room>.txt into the builder that holds it (single-line CAMS entries)."""
import sys,re,glob
T='/home/user/machine_vision-test/game/tools/'
for r in sys.argv[1:]:
    new=open(f'plan/cams_{r}.txt').read().strip().rstrip(','); n=0
    for f in glob.glob(T+'rooms_hosp_g*.py'):
        s=open(f).read(); L=s.split('\n')
        for i,l in enumerate(L):
            if re.match(rf'    {r}=\[\(\(',l): L[i]='    '+new+(')' if l.endswith('])') else ','); n+=1; open(f,'w').write('\n'.join(L)); print(r,f[-18:])
    assert n==1,(r,n)
