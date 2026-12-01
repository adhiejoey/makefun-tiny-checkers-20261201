import json,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
ST=[];JM=[]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);a=[];b=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  x=r+dr;y=f+df;X=r+2*dr;Y=f+2*df
  a.append(x*4+(y>>1)if 0<=x<8 and 0<=y<8 else -1)
  b.append(X*4+(Y>>1)if 0<=X<8 and 0<=Y<8 else -1)
 ST.append(tuple(a));JM.append(tuple(b))
PM=[];PK=[]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 PM.append([0,0,2,4,7,11,16,0][r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f in(0,7)))
 PK.append(min(f,7-f)+min(r,7-r))
KV=175;MATE=100000;MT=MATE-500;MU=MT;LIMIT=17000;CR=(0xF0000000,15)
TT={};KL=[0]*128;HI=[0]*1024
N=LIM=0
class A(Exception):pass
def jps(q,s,kg,sd,oc,th,pa,cp,out):
 ds=(0,1,2,3)if kg else((0,1)if sd==0 else(2,3));an=False
 for d in ds:
  md=ST[q][d];ld=JM[q][d]
  if ld<0 or(oc>>ld)&1 or md<0 or not(th>>md)&1:continue
  an=True;c2=cp|(1<<md)
  if not kg and(1<<ld)&CR[sd]:out.append((s|ld<<5|1024,c2,pa+(ld,)))
  else:jps(ld,s,kg,sd,oc&~(1<<md)&~(1<<q)|(1<<ld),th&~(1<<md),pa+(ld,),c2,out)
 if not an and cp:out.append((s|q<<5,cp,pa))
def gen(B,W,K,sd):
 us=(B,W)[sd];th=(W,B)[sd];oc=B|W;cp=[];m=us
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;jps(q,q,(K>>q)&1,sd,oc,th,(q,),0,cp)
 if cp:return cp
 mv=[];m=us
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;kg=(K>>q)&1
  for d in((0,1,2,3)if kg else((0,1)if sd==0 else(2,3))):
   t=ST[q][d]
   if t>=0 and not(oc>>t)&1:
    cr=1 if not kg and(1<<t)&CR[sd]else 0
    mv.append((q|t<<5|cr<<10,0,(q,t)))
 return mv
def make(B,W,K,sd,m,cp):
 f=m&31;t=m>>5&31;u=(1<<f)|(1<<t)
 if sd==0:B^=u;W&=~cp
 else:W^=u;B&=~cp
 K&=~cp
 if m&1024:K|=1<<t
 elif(K>>f)&1:K^=u
 return B,W,K
def ev(B,W,K,sd):
 s=0;a=0
 for q in range(32):
  if(B>>q)&1:sg=1;qq=q
  elif(W>>q)&1:sg=-1;qq=31-q
  else:continue
  if(K>>q)&1:s+=sg*(KV+PK[qq]);a+=sg*KV
  else:s+=sg*(100+PM[qq]);a+=sg*100
 s+=a*(24-B.bit_count()-W.bit_count())//96
 return s if sd==0 else -s
def sr(B,W,K,sd,dp,al,be,pl,q):
 global N
 N+=1
 if LIM and N>=LIM:raise A
 if q>=40:return 0
 k=B|(W<<32)|(K<<64)|(sd<<96)|(q<<97);e=TT.get(k)
 if e and e[0]>=dp:
  s=e[1]+(-pl if e[1]>MT else pl if e[1]<-MU else 0)
  if e[2]==1:return s
  if e[2]==2 and s>=be:return s
  if e[2]==3 and s<=al:return s
 mv=gen(B,W,K,sd)
 if not mv:return -MATE+pl
 if dp<=0 and not mv[0][1]:return ev(B,W,K,sd)
 tm=(e[3],e[4])if e else(0,0);kl=KL[pl];h=lambda m:(m&31)*32+(m>>5&31)
 def ok(x):
  m,c=x[0],x[1]
  if(m,c)==tm:return 100000
  if c:return 10000+c.bit_count()*32+(c&K).bit_count()*16+(64 if m&1024 else 0)
  if m&1024:return 512
  if m==kl:return 400
  return HI[h(m)]
 mv.sort(key=ok,reverse=True)
 bs=-MATE-1;bm=mv[0][0];bc=0;a0=al
 for m,c,p in mv:
  B2,W2,K2=make(B,W,K,sd,m,c)
  s=-sr(B2,W2,K2,sd^1,dp-1,-be,-al,pl+1,0 if c else q+1)
  if s>bs:bs=s;bm=m;bc=c
  if s>al:al=s
  if al>=be:
   if not c and not m&1024:
    KL[pl]=m;HI[h(m)]+=dp*dp+1
   break
 s2=bs+pl if bs>MT else bs-pl if bs<-MU else bs
 TT[k]=(dp,s2,3 if bs<=a0 else 2 if bs>=be else 1,bm,bc)
 return bs
def think(B,W,K,sd,q):
 global N,LIM
 mv=gen(B,W,K,sd)
 if len(mv)<2:return mv[0] if mv else None
 N=0;sc=[0]*len(mv);od=[*range(len(mv))];be=mv[0]
 for d in range(1,40):
  LIM=LIMIT*(d>1)
  try:
   al=-MATE-1
   for i in od:
    m,c,p=mv[i];B2,W2,K2=make(B,W,K,sd,m,c)
    sc[i]=-sr(B2,W2,K2,sd^1,d-1,-MATE-1,-al,1,0 if c else q+1)
    if sc[i]>al:al=sc[i]
   od.sort(key=lambda i:-sc[i]);be=mv[od[0]]
   if sc[od[0]]>MT:break
  except A:break
 return be
def post(p,b):
 r=u.Request(U+p,data=json.dumps(b).encode())
 with u.urlopen(r) as x:return json.load(x)
def parse(pos):
 s=pos.split();B=W=K=0
 for i,ch in enumerate(s[0]):
  if ch in'bBwW':
   if ch in'bB':B|=1<<i
   else:W|=1<<i
   if ch<'a':K|=1<<i
 return B,W,K,s[1]!='b',int(s[2])
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  B,W,K,sd,q=parse(g["position"]);mv=think(B,W,K,sd,q)
  ms=''.join(chr(97+(t&3)*2+((t>>2)&1))+str((t>>2)+1)for t in mv[2])if mv else g["legal_moves"][0]
  if ms not in g["legal_moves"]:ms=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":ms})
