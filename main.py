import os
f,=os.listdir('/input')
a=open('/input/'+f).read().split()
o=open('/output/'+f[:-2]+'out','w')
while a[1:]:
 r,c=map(int,a[1:3]);w=c+1;h='#'*w;g=h+'#'.join(a[3:3+r])+h;a=a[2+r:];e=g.index('E');v=f={g.index('S')};d=0
 while f and e not in f:
  d+=1;f={p+q for p in f for q in(1,-1,w,-w)if g[p+q]>'#'}-v;v|=f
 print(d*(e in f)or-1,file=o)
