from glob import*
f=glob('/input/*')[0]
L=open(f).read().split()
o='';i=1
while i<len(L):
 r,c=int(L[i]),int(L[i+1]);w=c+2;h='#'*-~w
 g=list(h+'##'.join(L[i+2:i+r+2])+h);i+=r+2
 s={g.index('S')};e=g.index('E');d=0
 while s and e not in s:
  for p in s:g[p]='#'
  s={n for p in s for n in(p-1,p+1,p-w,p+w)if g[n]in'.E'}
  d+=1
 o+=f'{d if e in s else-1}\n'
open('/output/'+f[7:-3]+'.out','w').write(o)
