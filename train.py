import openpyxl,re,json,math,statistics as st,collections,csv
from scipy.stats import fisher_exact
from pathlib import Path
rows=list(openpyxl.load_workbook('sms.xlsx').active.values)[1:]
assert all(all(v is not None for v in r) for r in rows)
hold={'Bank Deposit Notification','Salary Credit Notification','Phishing - Government Scheme Scam','Phishing - Wrong Number Refund Scam'}
def tokens(t):return re.findall('[a-z]+',t.lower())
data=[]; counts=[collections.Counter(),collections.Counter()];n=[0,0]
for i,t,y,s,u in rows:
 flag=int("[LINK]" in t)
 data.append([i,t,y,s,flag,s in hold])
 if s not in hold:
  counts[y].update(tokens(t));n[y]+=1
assert not set(r[-1] for r in rows if r[3] in hold)&set(r[-1] for r in rows if r[3] not in hold)
v=set(counts[0])|set(counts[1])
def lp(y,w):return math.log((counts[y][w]+1)/(sum(counts[y].values())+len(v)))
weights={w:lp(1,w)-lp(0,w) for w in sorted(v)}
prior=math.log(n[1]/n[0])
for r in data:r.append(1/(1+math.exp(-prior-sum(weights.get(w,0) for w in tokens(r[1])))))
test=[r for r in data if r[5]]
cm=collections.Counter((r[2],int(r[-1]>=.5)) for r in test)
L=sorted(len(r[1]) for r in data)
tab=[[sum(r[2]==y and r[4]==f for r in data) for f in [1,0]] for y in [1,0]]
print(cm,tab,fisher_exact(tab),st.mean(L),st.median(L),st.stdev(L),st.quantiles(L),min(L),max(L),n)
print(collections.Counter(r[2] for r in data if 'otp' in tokens(r[1])))
print([(r[0],r[1]) for r in data if r[4]][:1])
out=dict(rows=data,w=weights,b=prior)

with open('check20.csv','w',newline='',encoding='utf8') as f:
 a=csv.writer(f);a.writerow(['ID','SMS','Your prediction','Actual','Model','Contact'])
 for r in sorted(test,key=lambda r:r[0])[:20]:a.writerow([r[0],r[1],'',r[2],int(r[-1]>=.5),r[4]])
cross=collections.Counter();folds={}
for group in sorted(set(r[3] for r in data)):
 counts=[collections.Counter(),collections.Counter()];n=[0,0]
 for _,t,y,s,*_ in data:
  if s!=group:counts[y].update(tokens(t));n[y]+=1
 v=set(counts[0])|set(counts[1])
 for i,t,y,s,*_ in data:
  if s!=group:continue
  logit=math.log(n[1]/n[0])+sum(lp(1,w)-lp(0,w) for w in tokens(t) if w in v)
  folds[i]=1/(1+math.exp(-logit))
  cross[y,int(logit>=0)]+=1
print(cross)
# Newcombe hybrid score interval for the risk difference
def wilson(x,n):
 z=1.95996398454;p=x/n
 c=(p+z*z/(2*n))/(1+z*z/n)
 h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)
 return c-h,c+h
d=4/405
lo,hi=wilson(4,405)
print(d-math.hypot(d-lo,wilson(0,595)[1]),hi)

for r in data:r.append(folds[r[0]])
# Fixed design comparison. Fit vocabulary and IDF separately for each training fold.
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from threadpoolctl import threadpool_limits
x=np.array([r[1] for r in rows]);y=np.array([r[2] for r in rows]);g=np.array([r[3] for r in rows])
assert len(rows)==1000 and len(set(g))==16
def fit(mask,kind):
 v=TfidfVectorizer(analyzer=kind,ngram_range=(3,5) if kind=='char' else (1,2),min_df=2)
 m=LogisticRegression(C=4).fit(v.fit_transform(x[mask]),y[mask])
 return v,m
with threadpool_limits(limits=1):
 for kind in ['word','char']:
  z=np.full(len(y),np.nan)
  for group in sorted(set(g)):
   t=g!=group
   v,m=fit(t,kind)
   z[~t]=m.predict_proba(v.transform(x[~t]))[:,1]
  assert np.isfinite(z).all()
  for r,p in zip(data,z):r.append(float(p))
  print(kind,collections.Counter(g[y!=(z>=.5)]))
 v,m=fit(np.ones(len(y),dtype=bool),'char')
 out['lr']={'bias':float(m.intercept_[0]),'terms':{k:[float(v.idf_[j]),float(m.coef_[0,j])] for k,j in v.vocabulary_.items()}}
 for r,p in zip(data,m.predict_proba(v.transform(x))[:,1]):r.append(float(p))
with open('validation.csv','w',newline='',encoding='utf8') as f:
 a=csv.writer(f);a.writerow(['ID','Category','Actual','Naive_Bayes','Word_LR','Character_LR'])
 for r in data:a.writerow([r[0],r[3],r[2],*r[7:10]])

Path('index.html').write_text(Path('template.html').read_text(encoding='utf8').replace('DATA_HERE',json.dumps(out).replace('<',r'\u003c')),encoding='utf8')
