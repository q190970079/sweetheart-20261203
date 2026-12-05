import json,os,re
e=lambda s:re.findall(r'\w+',s)
n=lambda s:[d for d in e(s)if d!='I'and d!=d.lower()]
for i in os.listdir('/input'):
 a,m,o,s=json.load(open('/input/'+i)).values()
 d='nap yay hype visit hug vent game'.split()['thelsab'.find(m[0])]
 if m[2]>'v':d='safe'
 m={d.lower()for d in e(s)if d[2:]}
 t=[]
 r=[]
 p=[]
 for o in o:
  if o[1]=='s':
   if m&set(e(o[6:].lower())):r+=n(o[6:])
  else:t=e(o[11:].lower())
 for o in sorted(set(n(s))):
  if not p or len(p[-1]+o)>99:p+=[o]
  else:p[-1]+=' '+o
 r=' '.join([a,d]+sorted(set(r)))
 if t==e(r.lower()):r+=' '+d
 open('/output/'+i[:-2]+'out','w').write(json.dumps({'remember':p,'reply':r}))