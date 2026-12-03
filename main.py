import json,os,urllib.request as r
U=os.environ['MAKEFUN_ENV_URL'].rstrip('/')
R=[s>>2 for s in range(32)];F=[(s&3)*2+(s>>2&1) for s in range(32)]
D=((1,-1),(1,1),(-1,-1),(-1,1))
def h(r,f):return r*4+f//2 if 0<=r<8 and 0<=f<8 else -1
P=[h(R[a]+x,F[a]+y) for a in range(32) for x,y in D]
J=[h(R[a]+2*x,F[a]+2*y) for a in range(32) for x,y in D]
M=[0]*32;K=[0]*32
for a in range(32):
 u,v=R[a],F[a];m=[0,0,2,4,7,11,16,0][u]+(3 if 2<=u<=5 and 2<=v<=5 else 0)-(v in(0,7))+(u==0)*(8 if v in(2,6) else 4 if v==4 else 0);M[a]=m;K[a]=3*(min(v,7-v)+min(u,7-u))-6
V=[[0]*32 for _ in range(4)]
for a in range(32):V[0][a]=100+M[a];V[1][a]=130+K[a];V[2][a]=-100-M[31-a];V[3][a]=-130-K[31-a]
C=[15<<28,15]
B=W=G=d=e=h=i=t=n=0
X=[]
A=[[0]*256 for _ in range(129)];Z=[[0]*256 for _ in range(129)]
T={};o=p=0
NB=8000;Q=100000
def pa(s,g=0):
 global B,W,G,d,e,h,i,t,n
 x=s.split();B=W=G=i=t=n=0
 for a,c in enumerate(x[0]):
  j='bBwW'.find(c)
  if j+1:b=1<<a;B|=b if j<2 else 0;W|=b if j>1 else 0;G|=b if j&1 else 0;t+=(100+30*(j&1))*(1-2*(j>1));i+=V[j][a];n+=1
 d=x[1]!='b';e=int(x[2]);h=g
def ju(a,b,c,f,l,v,w,y,s,n):
 o=0
 for x in range(f,l+1):
  g=J[b*4+x];k=P[b*4+x]
  if g<0 or v>>g&1 or not w>>k&1:continue
  o=1;u=y|1<<k
  if not c and C[d]>>g&1:A[s][n]=a|g<<5|1024;Z[s][n]=u;n+=1
  else:n=ju(a,g,c,f,l,v&~(1<<k),w&~(1<<k),u,s,n)
 if not o and y:A[s][n]=a|b<<5;Z[s][n]=y;n+=1
 return n
def ge(s):
 u,v=(B,W) if d==0 else (W,B);w=B|W;n=0;m=u
 while m:
  b=m&-m;a=b.bit_length()-1;m^=b;k=G>>a&1;f=0 if k or d==0 else 2;n=ju(a,a,k,f,3 if k else f+1,w&~b,v,0,s,n)
 if n:return n
 m=u
 while m:
  b=m&-m;a=b.bit_length()-1;m^=b;k=G>>a&1;f=0 if k or d==0 else 2;l=3 if k else f+1
  for x in range(f,l+1):
   g=P[a*4+x]
   if g<0 or w>>g&1:continue
   A[s][n]=a|g<<5|1024*(not k and C[d]>>g&1);Z[s][n]=0;n+=1
 return n
def mk(m,c):
 global B,W,G,d,e,h,i,t,n
 X.append((B,W,G,d,e,i,t,n));f=m&31;g=m>>5&31;v=m>>10&1;w=G>>f&1;u=2*d;i-=V[u+w][f];i+=V[u+(1 if v or w else 0)][g]
 if v:t+=30-60*d
 y=c
 while y:
  b=y&-y;a=b.bit_length()-1;y^=b;k=G>>a&1;t+=(130 if k else 100)*(1-2*d);i-=V[2-u+k][a]
 if d==0:B=B^1<<f|1<<g;W&=~c
 else:W=W^1<<f|1<<g;B&=~c
 G&=~c
 if w:G^=1<<f|1<<g
 elif v:G|=1<<g
 n-=c.bit_count();e=0 if c else e+1;d^=1;h+=1
def um():
 global B,W,G,d,e,i,t,n,h
 B,W,G,d,e,i,t,n=X.pop();h-=1
def od(s,n,a,b):
 m=A[s];z=Z[s];y=[0]*n
 for j in range(n):
  v=m[j];c=z[j]
  k=0
  if v==a and c==b:k=60000
  elif c:k=50000+(c.bit_count()*4+(c&G).bit_count())*2+(v>>10&1)
  elif v>>10&1:k=40000
  y[j]=k
 for j in range(1,n):
  v=m[j];c=z[j];k=y[j];g=j-1
  while g>=0 and y[g]<k:m[g+1]=m[g];z[g+1]=z[g];y[g+1]=y[g];g-=1
  m[g+1]=v;z[g+1]=c;y[g+1]=k
def ng(w,a,b,s):
 global o
 o+=1
 if p and o>=p:raise StopIteration
 if e>=40:return 0
 n=ge(s)
 if n==0:return -Q+s
 if h>=400:return 0
 if s>=128 or w<=0 and Z[s][0]==0:return (i+int(t*(24-n)/96))*(1-2*d)
 if w<0:w=0
 k=(B,W,G,d,e);f=T.get(k);A_=B_=0
 if f:
  A_=f[3];B_=f[4]
  if f[0]>=w and (f[1]==1 or f[1]==2 and f[2]>=b or f[1]==3 and f[2]<=a):return f[2]
 od(s,n,A_,B_);m=A[s];z=Z[s];e0=a;u=-Q-1;g=m[0];D=z[0]
 for j in range(n):
  v=m[j];y=z[j];mk(v,y);x=-ng(w-1,-b,-a,s+1);um()
  if x>u:u=x;g=v;D=y
  if x>a:a=x
  if a>=b:break
 T[k]=(w,3 if u<=e0 else 2 if u>=b else 1,u,g,D)
 return u
def th(l):
 global T,o,p
 v=[]
 for x in l:
  s=[(ord(x[j+1])-49)*4+(ord(x[j])-97)//2 for j in range(0,len(x),2)];c=0
  for a,b in zip(s,s[1:]):
   if abs(R[b]-R[a])==2:c|=1<<((R[a]+R[b])//2*4+((F[a]+F[b])//2>>1))
  f,g=s[0],s[-1];v.append((f|g<<5|1024*(not G>>f&1 and C[d]>>g&1),c,x))
 T={}
 O=[*range(len(v))];E=[0]*len(v);b=v[0][2];o=0
 for a in range(1,65):
  p=0 if a==1 else NB;w=-Q-1
  try:
   for j in O:
    m,c,_=v[j];mk(m,c);x=-ng(a-1,-Q-1,-w,1);um();E[j]=x
    if x>w:w=x
  except StopIteration:break
  O.sort(key=lambda j:-E[j]);b=v[O[0]][2]
  if E[O[0]]>=Q-128:break
 return b
def po(y,z):
 return json.loads(r.urlopen(r.Request(U+y,data=json.dumps(z).encode()),timeout=30).read())
while 1:
 g=po('/game',{})
 if g.get('status')=='done':break
 pa(g['position'],g.get('plies',0));po('/move',{'game':g['game'],'move':th(g['legal_moves'])})
