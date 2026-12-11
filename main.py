import bisect,glob
p=glob.glob('/input/*.in')[0]
i=map(int,open(p).read().split());n=next
o=open(f'/output{p[6:-2]}out','w')
for _ in[0]*n(i):
 d=[]
 for _ in[0]*n(i):
  x=n(i);j=bisect.bisect(d,x-1);d[j:j+1]=x,
 print(len(d),file=o)