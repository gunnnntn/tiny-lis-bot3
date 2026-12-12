from bisect import*
from glob import*
f,=glob('/input/*')
w=open('/output'+f[6:-2]+'out','w')
for v in[*open(f)][2::2]:
 t=[]
 for x in map(int,v.split()):j=bisect(t,x-1);t[j:j+1]=x,
 print(len(t),file=w)