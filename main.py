import os
f=os.listdir('/input')[0];t=iter(open('/input/'+f).read().split());o=[]
for _ in[0]*int(next(t)):
 r,c=int(next(t)),int(next(t));g=''.join(next(t)for _ in[0]*r);d={g.find('S'):0};q=[g.find('S')]
 for i in q:
  for x in i+1,i-1,i+c,i-c:
   if 0<=x<len(g)and(x//c==i//c or x%c==i%c)and g[x]!='#'and x not in d:d[x]=d[i]+1;q+=x,
 o+=str(d.get(g.find('E'),-1)),
open('/output/'+f[:-2]+'out','w').write('\n'.join(o))
