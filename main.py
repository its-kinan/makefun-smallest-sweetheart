import json,os,re
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
W=re.compile(r'[^\W_]+')
w=lambda s:W.findall(s)
N=lambda s:[x for x in w(s)if x!='I' and x[0].isupper()]
def a(d):
 n,m,h,g=d['name'],d['mood'],d['history'],d['message']
 q={x.lower() for x in w(g)if len(x)>2}
 r=[]
 for x in h:
  if x[0]=='u':
   t=x[6:]
   if any(len(y)>2 and y.lower() in q for y in w(t)):r+=[y for y in N(t)if y not in r]
 p='Oh %s, %s! '%(n,M[m])+('I remember '+' and '.join(r)+'. 'if r else '')+'tell me more.'
 e,c=[],'noted'
 for y in N(g):
  if len(c)+len(y)>99:e.append(c);c='noted'
  c+=' '+y
 if c>'noted':e.append(c)
 return{'reply':p,'remember':e[:10]}
I=os.environ.get('MAKEFUN_INPUT_DIR','/input');O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
f=[x for x in os.listdir(I)if x.endswith('.in')]if os.path.isdir(I)else[]
os.makedirs(O,exist_ok=True)
for x in f:
 d=json.load(open(os.path.join(I,x),encoding='utf-8'))
 open(os.path.join(O,x[:-3]+'.out'),'w').write(json.dumps(a(d))+'\n')
