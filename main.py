import os,glob
def f(s):
 a=s.split()or[0];i=1;o=[]
 for _ in[0]*int(a[0]):
  r,c=map(int,a[i:i+2]);i+=2;g=a[i:i+r];i+=r
  j=''.join(g);q=[divmod(j.find('S'),c)+(0,)];e=divmod(j.find('E'),c);d={q[0][:2]};z=-1
  for x,y,k in q:
   if(x,y)==e:z=k;break
   for u,v in(1,0),(-1,0),(0,1),(0,-1):
    n=x+u,y+v
    if r>n[0]>=0<=n[1]<c and g[n[0]][n[1]]!='#'and n not in d:d|={n};q+=(*n,k+1),
  o+=str(z),
 return'\n'.join(o)
p=glob.glob('/input/*.in')
if p:
 d=os.getenv('MAKEFUN_OUTPUT_DIR')or'/output';os.makedirs(d,exist_ok=1)
 for x in p:open(d+'/'+x[7:-3]+'.out','w').write(f(open(x).read())+'\n')
else:print(f(open(0).read()))
