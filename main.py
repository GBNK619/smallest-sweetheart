import sys,os,json,re,glob
from pathlib import Path
M={"happy":"yay","sad":"sorry","tired":"rest","anxious":"breathe","angry":"vent","excited":"thrilling","lonely":"company","bored":"game"}
W=re.compile(r"[^\W_]+").findall
def N(w):
 return w!="I"and w[0].isupper()
def L(t):
 return{w.lower()for w in W(t)if len(w)>2}
def S(c):
 n=c["name"];m=M[c["mood"]];g=set(W(n));q=L(c["message"]);r=[];l=None
 for x in c["history"]:
  if x[:10]=="companion:":l=x[10:]
  elif x[:5]=="user:":
   b=x[5:]
   if L(b)&q:r+=[w for w in W(b)if N(w)and w not in g and w not in r]
 t="".join(" "+x for x in r);p=n+", "+m+"!"+t
 if l is not None and[w.lower()for w in W(p)]==[w.lower()for w in W(l)]:p=m+", "+n+"!"+t
 a=[]
 for w in W(c["message"]):
  if N(w)and w not in a:a.append(w)
 e=[];u=""
 for w in a:
  v=w if not u else u+" "+w
  if len(v)>100:e.append(u);u=w
  else:u=v
 if u:e.append(u)
 return{"reply":p,"remember":e[:10]}
def R(i,o):
 c=json.loads(open(i,encoding="utf-8").read().strip())
 Path(o).parent.mkdir(parents=True,exist_ok=True)
 open(o,"w",encoding="utf-8").write(json.dumps(S(c),ensure_ascii=False)+"\n")
a=sys.argv[1:]
s=a[0]if a else os.environ.get("MAKEFUN_INPUT_DIR","/input")
d=a[1]if len(a)>1 else os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
if os.path.isfile(s):
 if os.path.isdir(d):
  b=os.path.basename(s);R(s,os.path.join(d,b[:-3]+".out"if b.endswith(".in")else b+".out"))
 else:R(s,d)
else:
 os.makedirs(d,exist_ok=True)
 for z in sorted(glob.glob(os.path.join(s,"*.in"))):R(z,os.path.join(d,os.path.basename(z)[:-3]+".out"))
