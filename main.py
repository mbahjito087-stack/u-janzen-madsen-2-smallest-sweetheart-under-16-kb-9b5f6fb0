import json,os,re
W=re.compile(r'[^\W_]+').findall
def N(s):return[x for x in W(s)if x[0].isupper()and x!='I']
I=os.environ.get('MAKEFUN_INPUT_DIR','/input');O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
f=[x for x in os.listdir(I)if x.endswith('.in')][0]
a,b,c,e=json.load(open(I+'/'+f)).values()
M='happy yay sad sorry tired rest anxious breathe angry vent excited thrilling lonely company bored game'.split()
w=M[M.index(b)+1]
g={x.lower()for x in W(e)if len(x)>2}
r=[]
for h in c:
 if h[:6]=='user: 'and any(x.lower()in g for x in W(h[6:])):
  for x in N(h[6:]):
   if x not in r:r.append(x)
p=a+', '+w+'! I am here with you'+(' and '+', '.join(r)if r else '')+', always near, always warm.'
k=[h[11:]for h in c if h[:11]=='companion: ']
if k and[x.lower()for x in W(p)]==[x.lower()for x in W(k[-1])]:p=p[:-1]+' again.'
q=[]
for x in N(e):
 if x not in q:q.append(x)
s=[]
for x in q:
 if s and len(s[-1])+1+len(x)<=100:s[-1]+=' '+x
 else:s.append(x)
os.makedirs(O,exist_ok=True)
open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':p,'remember':s})+'\n')
