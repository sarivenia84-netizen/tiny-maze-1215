import os
for f in os.listdir('/input'):
 T=open('/input/'+f).read().split();i=1;A=''
 for _ in[0]*int(T[0]):
  R=int(T[i]);C=int(T[i+1]);g=list(''.join(T[i+2:i+R+2]));i+=R+2
  p=g.index('S');E=g.index('E');g[p]='#';Q=[(p,0)];h=0
  while h<len(Q):
   p,d=Q[h];h+=1;c=p%C
   if p==E:break
   for e in(C,-C,c<C-1,-(c>0)):
    q=p+e
    if 0<=q<len(g)and g[q]!='#':g[q]='#';Q.append((q,d+1))
  else:d=-1
  A+=str(d)+'\n'
 open('/output/'+f[:-2]+'out','w').write(A)