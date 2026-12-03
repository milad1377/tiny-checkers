import json,os,sys,urllib.request as u
E=os.environ['MAKEFUN_ENV_URL']
R=[1,1,-1,-1];F=[-1,1,-1,1]
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
for s in range(32):
 r=s//4;f=(s%4)*2+r%2
 for d in range(4):
  a=r+R[d];b=f+F[d]
  if 0<=a<8 and 0<=b<8:S[s][d]=a*4+b//2
  a+=R[d];b+=F[d]
  if 0<=a<8 and 0<=b<8:J[s][d]=a*4+b//2
A=[0,0,2,4,7,11,16,0];M=[];K=[]
for s in range(32):
 r=s//4;f=(s%4)*2+r%2;v=A[r]
 if 2<=r<=5 and 2<=f<=5:v+=3
 if f==0 or f==7:v-=1
 if r==0:v+=8 if f in(2,6) else 4 if f==4 else 0
 M.append(v);c=min(f,7-f)+min(r,7-r);K.append(3*c-6)
V=[[0]*32 for _ in range(5)]
for s in range(32):V[1][s]=100+M[s];V[2][s]=130+K[s];V[3][s]=-100-M[31-s];V[4][s]=-130-K[31-s]
MV=[0,100,130,-100,-130]
TT={};KL={};HS={};ND=[0];BD=40000
class X(Exception):pass
DR=((),(0,1),(0,1,2,3),(2,3),(0,1,2,3))
def jp(b,s,p,sd,pa,tk,o):
 a=0
 for d in DR[p]:
  l=J[s][d]
  if l<0 or b[l]:continue
  m=S[s][d];q=b[m]
  if not q or (q<3)==(sd==0):continue
  a=1;b[m]=0;b[s]=0;b[l]=p
  if p%2 and(l>=28 if sd==0 else l<4):o.append((pa+(l,),tk+(m,)))
  else:jp(b,l,p,sd,pa+(l,),tk+(m,),o)
  b[m]=q;b[s]=p;b[l]=0
 if not a and tk:o.append((pa,tk))
def gn(b,sd):
 o=[];w=[]
 for s in range(32):
  p=b[s]
  if p and(p<3)==(sd==0):
   j=[];jp(b,s,p,sd,(s,),(),j);o+=j
   if not j:
    for d in DR[p]:
     t=S[s][d]
     if t>=0 and not b[t]:w.append(((s,t),()))
 return o or w
def do(b,m,sd):
 pa,cp=m;p=b[pa[0]];b[pa[0]]=0;cc=[]
 for c in cp:cc.append(b[c]);b[c]=0
 t=pa[-1];w=p%2 and(t>=28 if sd==0 else t<4);b[t]=p+1 if w else p
 return(p,w,tuple(cc))
def ev(b,sd):
 m=t=n=0
 for s,p in enumerate(b):
  if p:m+=MV[p];t+=V[p][s];n+=1
 s=t+m*(24-n)//96
 return s if sd==0 else -s
def sc(b,sd,m,e,pl):
 s=0
 if e and m==e[3]:s+=10000
 for c in m[1]:s+=130 if b[c]%2==0 else 100
 p=b[m[0][0]];t=m[0][-1]
 if p%2 and(t>=28 if sd==0 else t<4):s+=40
 if KL.get(pl)==m:s+=500
 return s+HS.get((m[0][0],m[0][-1]),0)
def sr(b,sd,d,a,be,pl,q):
 ND[0]+=1
 if ND[0]>BD:raise X
 if q>=40:return 0
 k=bytes(b)+bytes([sd,q]);e=TT.get(k)
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1:a=max(a,e[2])
  else:be=min(be,e[2])
  if a>=be:return e[2]
 ms=gn(b,sd)
 if not ms:return -99990+pl
 if d<=0 and not ms[0][1]:return ev(b,sd)
 ms.sort(key=lambda m:sc(b,sd,m,e,pl),reverse=True)
 bs=-10**9;bm=ms[0];ao=a
 for m in ms:
  b2=list(b);do(b2,m,sd)
  s=-sr(b2,1-sd,d-1,-be,-a,pl+1,0 if m[1] else q+1)
  if s>bs:bs=s;bm=m
  if s>a:a=s
  if a>=be:
   KL[pl]=m;HS[(m[0][0],m[0][-1])]=HS.get((m[0][0],m[0][-1]),0)+d*d
   break
 if len(TT)>400000:TT.clear()
 TT[k]=(d,2 if bs<=ao else 1 if bs>=be else 0,bs,bm)
 return bs
def bm(b,sd,q):
 ms=gn(b,sd)
 if len(ms)==1:return ms[0]
 best=ms[0];ND[0]=0;ps={m:0 for m in ms}
 for d in range(1,11):
  try:
   ms.sort(key=lambda m:-ps[m]);bs=-10**9;bb=ms[0];nw={}
   for m in ms:
    b2=list(b);do(b2,m,sd)
    s=-sr(b2,1-sd,d-1,-10**9,10**9,1,0 if m[1] else q+1)
    nw[m]=s
    if s>bs:bs=s;bb=m
   best=bb;ps=nw
  except X:break
 return best
def tx(m):
 s=''
 for q in m[0]:
  r=q//4;f=(q%4)*2+r%2;s+=chr(97+f)+str(r+1)
 return s
def post(p,y):
 r=u.Request(E+p,data=json.dumps(y).encode(),headers={'content-type':'application/json'})
 with u.urlopen(r) as z:return json.load(z)
def main():
 while True:
  g=post('/game',{})
  if g.get('status')=='done':break
  while g.get('status')=='your_move':
   f=g['position'].split();b=[0]*32
   for i,ch in enumerate(f[0]):b[i]='.bBwW'.index(ch)
   sd=0 if f[1]=='b' else 1;q=int(f[2]);lg=g['legal_moves']
   try:m=bm(b,sd,q)
   except Exception as ex:print('ERR',ex,file=sys.stderr);m=None
   t=tx(m) if m else lg[0]
   if t not in lg:print('ILLEGAL',t,lg,file=sys.stderr);t=lg[0]
   try:g=post('/move',{'game':g['game'],'move':t})
   except Exception:g=post('/game',{})
  print(g.get('game'),g.get('outcome'),g.get('reason'),file=sys.stderr)
 print('done',g.get('wins'),g.get('draws'),g.get('losses'),file=sys.stderr)
main()
