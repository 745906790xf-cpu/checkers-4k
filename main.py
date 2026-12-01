import json,os;from urllib.request import*
U=os.getenv("MAKEFUN_ENV_URL")
I=-100001
S=[-1]*128;J=S[:]
for q in range(32):
 r=q//4;f=(q&3)*2+r%2
 for d in range(4):
  u=(1,1,-1,-1)[d];v=(-1,1,-1,1)[d];a=r+u;b=f+v
  if 0<=a<8 and 0<=b<8:S[q*4+d]=a*4+b//2
  a+=u;b+=v
  if 0<=a<8 and 0<=b<8:J[q*4+d]=a*4+b//2
MP=(-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1)
KP=(-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6)
PP=MP+KP
def jp(st,q,k,f,l,oc,tn,tk,cr,mv,cp):
 a=0
 for d in range(f,l+1):
  n=J[q*4+d]
  if n<0 or oc>>n&1:continue
  m=S[q*4+d]
  if not tn>>m&1:continue
  a=1;t=tk|1<<m
  if not k and cr>>n&1:mv.append(st|n<<5|1024);cp.append(t)
  else:jp(st,n,k,f,l,oc&~(1<<m),tn&~(1<<m),t,cr,mv,cp)
 if not a and tk:mv.append(st|q<<5);cp.append(tk)
def gn(us,tn,kg,sd):
 oc=us|tn;cr=(15,0xF0000000)[sd];mv=[];cp=[];qm=[];qc=[];u=us
 while u:
  l=u&-u;q=l.bit_length()-1;u^=l;k=kg>>q&1
  jp(q,q,k,0 if k else 2*sd,3 if k else 1+2*sd,oc^(1<<q),tn,0,cr,mv,cp)
  for d in range(0 if k else 2*sd,4 if k else 2+2*sd):
   t=S[q*4+d]
   if t>=0 and not oc>>t&1:qm.append(q|t<<5|(1024 if not k and cr>>t&1 else 0));qc.append(0)
 return(mv,cp)if mv else(qm,qc)
def ev(B,W,K,sd):
 t=0;mt=0
 for M,s in((B,1),(W,-1)):
  x=M
  while x:
   l=x&-x;q=l.bit_length()-1;x^=l;k=K>>q&1;v=100+30*k
   mt+=s*v;t+=s*(v+PP[k*32+(q if s>0 else 31-q)])
 t+=mt*(24-B.bit_count()-W.bit_count())//24
 return t if sd==0 else -t
def ap(B,W,K,sd,m,c,q):
 f=m&31;t=m>>5&31
 if sd==0:B=B^(1<<f)|(1<<t);W&=~c
 else:W=W^(1<<f)|(1<<t);B&=~c
 K&=~c
 if K>>f&1:K=K&~(1<<f)|(1<<t)
 elif m>>10&1:K|=1<<t
 return B,W,K,1-sd,0 if c else q+1
TT={};ND=[0];AB=[0];KL=[0]*512;H=[0]*1024
def sr(B,W,K,sd,q,d,al,be,pl,cl):
 ND[0]+=1
 if ND[0]>=20000:AB[0]=1;return 0
 if q>=40 or cl<=0:return 0
 key=(B,W,K,sd,q);e=TT.get(key);tm=-1;tc=0
 if e and e[0]>=d:
  s=e[1];s+=((s>99000)-(s<-99000))*-pl
  if e[2]==1 or e[2]==2 and s>=be or e[2]==3 and s<=al:return s
  tm=e[3];tc=e[4]
 mv,cp=gn(B if sd==0 else W,W if sd==0 else B,K,sd)
 if not mv:return -100000+pl
 if d<=0 and not cp[0]:return ev(B,W,K,sd)
 ol=[]
 for m,c in zip(mv,cp):
  v=600000000 if m==tm and c==tc else 500000000+c.bit_count()*8+(c&K).bit_count()*2 if c else 300000000 if m==KL[pl*2] else H[m&1023]
  ol.append((v,m,c))
 ol.sort(reverse=True)
 a0=al;best=I;bm=ol[0][1];bc=ol[0][2]
 for v,m,c in ol:
  B2,W2,K2,s2,q2=ap(B,W,K,sd,m,c,q)
  s=-sr(B2,W2,K2,s2,q2,d-1,-be,-al,pl+1,cl-1)
  if AB[0]:return 0
  if s>best:best=s;bm=m;bc=c
  if s>al:al=s
  if al>=be:
   if not c and m<1024:KL[pl*2]=m;H[m&1023]+=d*d
   break
 st=best+((best>99000)-(best<-99000))*pl
 TT[key]=(d,st,3 if best<=a0 else 2 if best>=be else 1,bm,bc)
 return best
def root(B,W,K,sd,q,cl,rm):
 if cl>396:TT.clear()
 if len(rm)==1:return rm[0][2]
 ND[0]=0;AB[0]=0;od=[(0,)+x for x in rm];best=od[0]
 for d in range(64):
  al=I
  for i,(a,m,c,s) in enumerate(od):
   B2,W2,K2,s2,q2=ap(B,W,K,sd,m,c,q)
   for be in(-al,100001):
    sc=-sr(B2,W2,K2,s2,q2,d,I,be,1,cl-1)
    if AB[0] or sc<al:break
   if AB[0]:break
   od[i]=(sc,m,c,s)
   if sc>al:al=sc
  if AB[0]:break
  od.sort(reverse=True);best=od[0]
  if best[0]>99871:break
 return best[3]
def parse(p):
 s=p.split();B=W=K=0
 for i,ch in enumerate(s[0]):
  v='.bBwW'.find(ch)
  if v:
   if v<3:B|=1<<i
   else:W|=1<<i
   if v in(2,4):K|=1<<i
 return B,W,K,s[1]!='b',int(s[2])
def pk(mv,K,sd):
 a=[(int(b)-1)*4+(ord(a)-97)//2 for a,b in zip(mv[::2],mv[1::2])]
 f=a[0];t=a[-1];c=0
 for x,y in zip(a,a[1:]):
  if abs(y//4-x//4)==2:
   r=(x//4+y//4)//2;g=((x&3)*2+(x>>2)%2+(y&3)*2+(y>>2)%2)//2
   c|=1<<r*4+g//2
 cr=0 if K>>f&1 else 1024 if t//4==7-7*sd else 0
 return f|t<<5|cr,c
def choose(pos,legal,plies):
 B,W,K,sd,q=parse(pos)
 return root(B,W,K,sd,q,400-plies,[(*pk(s,K,sd),s) for s in legal])
def post(p,b):
 r=Request(U+p,data=json.dumps(b).encode())
 with urlopen(r) as x:return json.load(x)
while(g:=post("/game",{}))["status"]!="done":
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"],g["plies"])})
