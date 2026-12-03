import json,os,re
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'beside','bored':'game'}
W=re.compile(r'\w+').findall
N=lambda s:[x for x in W(s)if x!='I'and x[0].isupper()]
I=os.getenv('MAKEFUN_INPUT_DIR')or'/input'
O=os.getenv('MAKEFUN_OUTPUT_DIR')or'/output'
for f in os.listdir(I):
 if f[-3:]=='.in':
  c=json.load(open(I+'/'+f,'rb'))
  m=c['message']
  g={x.lower()for x in W(m)if len(x)>2}
  H=c['history']
  u=[h[6:]for h in H if h[0]=='u']
  v=[h[11:]for h in H if h[0]=='c']
  q=[]
  for l in u:
   if any(len(x)>2 and x.lower()in g for x in W(l)):
    for y in N(l):
     if y not in q:q.append(y)
  r=c['name']+', '+M[c['mood']]+'! '+('i remember '+' '.join(q)+'.'if q else'tell me more.')
  if v and[x.lower()for x in W(r)]==[x.lower()for x in W(v[-1])]:r+=' again.'
  e=[];t=''
  for y in N(m):
   if len(t)+1+len(y)>100:e.append(t);t='mentioned '+y
   else:t=(t+' '+y)if t else'mentioned '+y
  if t:e.append(t)
  p=O+'/'+f[:-3]+'.out'
  open(p,'w').write(json.dumps({'reply':r,'remember':e})+'\n')
  os.chmod(p,0o644)
