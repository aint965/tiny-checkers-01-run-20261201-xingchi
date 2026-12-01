import json,os,urllib.request
E=os.environ["MAKEFUN_ENV_URL"]
M=100000
N=9000
SP=tuple((lambda r,f,a,b:(r+a)*4+(f+b)//2 if 0<=r+a<8 and 0<=f+b<8 else-1)(q>>2,(q&3)*2+(q>>2)%2,1 if d<2 else-1,-1 if d%2==0 else 1)for q in range(32)for d in range(4))
MP=(-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1)
KP=(-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6)
T={};UD=[None]*256;PL=[];HI=[0]*2048
B=W=K=Y=U=NN=GL=RP=0
def P(s):
 global B,W,K,Y,U
 f=s.split();B=W=K=0
 for i,c in enumerate(f[0]):
  if c!='.':
   v=1<<i
   if c in'bB':B|=v
   else:W|=v
   if c.isupper():K|=v
 Y=f[1]=='w';U=int(f[2])
def Ge(us,tm):
 oc=us|tm;mv=[];cp=[];mn=((0,1),(2,3))[Y]
 def Rc(f0,q,kg,fi,la,oc,th,tk,ph):
  an=False
  for d in range(fi,la+1):
   md=SP[q*4+d]
   if md<0:continue
   ld=SP[md*4+d]
   if ld<0 or oc>>ld&1:continue
   if not th>>md&1:continue
   an=True;nt=tk|1<<md
   if not kg and(ld>>2)==7^7*Y:
    mv.append(f0|ld<<5|1<<10);cp.append(nt)
    if RP:PL.append(ph+[ld])
   else:
    ph.append(ld);Rc(f0,ld,kg,fi,la,oc&~(1<<md),th&~(1<<md),nt,ph);ph.pop()
  if not an and tk:
   mv.append(f0|q<<5);cp.append(tk)
   if RP:PL.append(ph[:])
 m=us
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;kg=K>>q&1;fi,la=(0,3)if kg else mn
  Rc(q,q,kg,fi,la,oc&~l,tm,0,[q])
 if mv:return mv,cp
 m=us
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;kg=K>>q&1;fi,la=(0,3)if kg else mn
  for d in range(fi,la+1):
   t=SP[q*4+d]
   if t>=0 and not oc>>t&1:
    cr=1 if not kg and(t>>2)==7^7*Y else 0
    mv.append(q|t<<5|cr<<10);cp.append(0)
    if RP:PL.append((q,t))
 return mv,cp
def V():
 a=100*((B&~K).bit_count()-(W&~K).bit_count())+150*((B&K).bit_count()-(W&K).bit_count())
 p=0;m=B|W
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;kg=K>>q&1;w=KP if kg else MP
  if B>>q&1:p+=w[q]
  else:p-=w[31-q]
 return(a+p+a*(24-(B|W).bit_count())//96)*(1,-1)[Y]
def Mk(m,c,pl):
 global B,W,K,Y,U
 UD[pl]=(B,W,K,Y,U)
 f=m&31;t=m>>5&31;cr=m>>10&1;wk=K>>f&1
 if Y:B&=~c;W&=~(1<<f);W|=1<<t
 else:W&=~c;B&=~(1<<f);B|=1<<t
 K&=~c
 if wk|cr:K|=1<<t
 if wk:K&=~(1<<f)
 U=0 if c else U+1;Y^=1
def Um(pl):
 global B,W,K,Y,U
 B,W,K,Y,U=UD[pl]
def S(d,al,be,pl):
 global NN
 NN+=1
 if GL and NN>=GL:raise RuntimeError
 if U>=40:return 0
 k=(B,W,K,Y,U);e=T.get(k);tv=-1;tc=0
 if e:
  tv=e[3];tc=e[4]
  if e[0]>=d:
   s=e[2]
   if e[1]==1 or(e[1]==2 and s>=be)or(e[1]==3 and s<=al):return s
 us,tm=(B,W)[Y],(W,B)[Y]
 mv,cp=Ge(us,tm)
 n=len(mv)
 if n==0:
  T[k]=(d,1,-M+pl,0,0);return-M+pl
 if d<=0 and cp[0]==0:return V()
 ix=sorted(range(n),key=lambda i:-(6000000 if mv[i]==tv and cp[i]==tc else(5000000+cp[i].bit_count()*400 if cp[i] else(4000000 if mv[i]>>10&1 else HI[Y*1024+(mv[i]&1023)]))))
 bs=-M-1;bm=mv[0];bc=cp[0];a0=al
 for i in ix:
  Mk(mv[i],cp[i],pl)
  s=-S(d-1,-be,-al,pl+1)
  Um(pl)
  if s>bs:bs=s;bm=mv[i];bc=cp[i]
  if s>al:al=s
  if al>=be:
   if cp[i]==0:HI[Y*1024+(mv[i]&1023)]+=d*d+1
   break
 T[k]=(d,3 if bs<=a0 else(2 if bs>=be else 1),bs,bm,bc)
 return bs
def R():
 global NN,GL,RP,PL
 us,tm=(B,W)[Y],(W,B)[Y]
 PL=[];RP=1;mv,cp=Ge(us,tm);RP=0
 n=len(mv)
 if n==1:return mv[0],cp[0],PL[0]
 sc=[0]*n;od=list(range(n));NN=0;be=0
 for d in range(1,65):
  GL=0 if d==1 else N;al=-M-1
  try:
   for i in od:
    Mk(mv[i],cp[i],0);s=-S(d-1,-M-1,-al,1);Um(0);sc[i]=s
    if s>al:al=s
  except RuntimeError:break
  od.sort(key=lambda i:-sc[i]);be=od[0]
  if sc[be]>=M-200:break
 if len(T)>250000:T.clear()
 return mv[be],cp[be],PL[be]
def C(g):
 P(g["position"]);l=g["legal_moves"]
 if len(l)==1:return l[0]
 try:
  m,c,p=R();t="".join("abcdefgh"[(q&3)*2+(q>>2)%2]+str((q>>2)+1)for q in p)
  if t in l:return t
 except Exception:pass
 return l[0]
def post(p,b):
 with urllib.request.urlopen(E+p,json.dumps(b).encode())as r:return json.load(r)
def main():
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   g=post("/move",{"game":g["game"],"move":C(g)})
 print("done:",g.get("wins"),"won,",g.get("draws"),"drawn,",g.get("losses"),"lost")
if __name__=="__main__":main()
