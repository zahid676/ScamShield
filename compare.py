import csv,random,collections,openpyxl,re,json
from pathlib import Path
from scipy.stats import binomtest
rows=list(openpyxl.load_workbook('sms.xlsx').active.values)[1:]
sample=random.Random(20261220).sample(rows,100)
labels=set(map(int,Path('chatgpt-positive.txt').read_text().split()))
v={int(r[0]):r for r in list(csv.reader(open('validation.csv')))[1:]}
assert [r[1] for r in sample]==[r[1] for r in list(csv.reader(open('llm-input.csv')))[1:]]
result=[[j,i,t,y,int(j in labels),*[int(float(z)>=.5) for z in v[i][3:]]] for j,(i,t,y,*_) in enumerate(sample,1)]
with open('paired.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['Sample','ID','Text','Actual','ChatGPT','NB','Word_LR','Char_LR']);w.writerows(result)
for k in range(4,8):
 print(k,collections.Counter((r[3],r[k]) for r in result))
print(len(set(r[2] for r in result)),len(set(r[3] for r in sample)))
print([(r[0],r[1],r[3:]) for r in result if len(set(r[3:]))>1][:6])
print(collections.Counter(len(r[1])//20 for r in rows))
print('cross-category identical',len(set(r[1] for r in rows)),len(set((r[1],r[3]) for r in rows)))
