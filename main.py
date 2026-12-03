import json,os,re,sys
W=re.compile(r'[^\W_]+').findall
M={"happy":"yay","sad":"sorry","tired":"rest","anxious":"breathe","angry":"vent","excited":"thrilling","lonely":"company","bored":"game"}
def N(w):return w!="I"and w[:1].isupper()
def L():
 a=sys.argv[1:];I=os.environ.get("MAKEFUN_INPUT_DIR","/input");O=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
 if len(a)>1:return a[0],a[1]
 if a and a[0].endswith(".in"):return a[0],os.path.join(O,os.path.basename(a[0])[:-3]+".out")
 f=sorted(x for x in os.listdir(I)if x.endswith(".in"))
 return os.path.join(I,f[0]),os.path.join(O,f[0][:-3]+".out")
i,o=L()
c=json.load(open(i,encoding="utf-8"))
n,m,h,g=c["name"],c["mood"],c["history"],c["message"]
s={w.lower()for w in W(g)if len(w)>2}
r=[]
for e in h:
 if e.startswith("user: "):
  t=W(e[6:])
  if any(len(w)>2 and w.lower()in s for w in t):
   for w in t:
    if N(w)and w not in r:r.append(w)
r=[w for w in r if w not in set(W(n))]
l=[]
for e in h:
 if e.startswith("companion: "):l=[w.lower()for w in W(e[11:])]
w=M[m];t=(" "+" ".join(r))if r else ""
p=f"{n}, {w}!{t}"
if[w.lower()for w in W(p)]==l:p=f"{w}, {n}!{t}"
d=[]
for w in W(g):
 if N(w)and w not in d:d.append(w)
b=[];u=""
for w in d:
 if u and len(u)+1+len(w)>100:b.append(u);u=w
 elif u:u+=" "+w
 else:u=w
if u:b.append(u)
t=json.dumps({"reply":p,"remember":b[:10]},ensure_ascii=False)+"\n"
os.makedirs(os.path.dirname(o)or".",exist_ok=True)
open(o,"w",encoding="utf-8").write(t)
