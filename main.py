import os
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
n=os.listdir(I)[0];t=open(I+'/'+n).read().split();i=1;r=[]
for _ in[0]*int(t[0]):
 R,C=map(int,t[i:i+2]);i+=2;g='#'.join(t[i:i+R]);i+=R;s,e=map(g.find,'SE');f={s};v=f;k=0
 while f and e not in f:
  f={y for x in f for y in(x-1,x+1,x-C-1,x+C+1)if 0<=y<len(g)and g[y]!='#'and y not in v};v|=f;k+=1
 r+=str(k if e in f else-1),
open(O+'/'+n[:-2]+'out','w').write('\n'.join(r))
