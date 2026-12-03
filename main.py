import json,re,glob
W=re.compile(r'[^\W_]+').findall
N=lambda s:[w for w in W(s) if w!='I' and w[0].isupper()]
M=dict(zip('happy sad tired anxious angry excited lonely bored'.split(),'yay hug nap calm vent hype visit game'.split()))

for f in glob.glob('/input/*.in'):
 d=json.load(open(f,encoding='utf8'));H=d['history']
 S={w for w in W(d['message'].lower()) if len(w)>2}
 R=[n for h in H if h[0]=='u' and any(w in S for w in W(h[6:].lower())) for n in N(h[6:])]
 r=' '.join([d['name'],M[d['mood']]]+R)
 C=[h[11:] for h in H if h[0]=='c']
 if C and W(C[-1].lower())==W(r.lower()):r+=' again'
 E=[]
 for n in N(d['message']):
  if E and len(E[-1])+len(n)<100:E[-1]+=' '+n
  else:E.append(n)
 open('/output/'+f[7:-3]+'.out','w').write(json.dumps({'reply':r,'remember':E})+'\n')
