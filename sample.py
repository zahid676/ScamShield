import random,openpyxl,csv
a=list(openpyxl.load_workbook('sms.xlsx').active.values)[1:]
with open('llm-input.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['Sample','Text'])
 for i,r in enumerate(random.Random(20261220).sample(a,100),1):w.writerow([i,r[1]])
