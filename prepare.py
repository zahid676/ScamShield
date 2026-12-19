"""Run only if rebuilding the masked data from the original Zenodo file."""
import openpyxl,re,sys,hashlib
from pathlib import Path
source=Path(sys.argv[1])
assert hashlib.md5(source.read_bytes()).hexdigest()=='c75f4d913d9e83da4da1e60e5b095593'
a=list(openpyxl.load_workbook(source).active.values)[1:]
def clean(t):
 t=re.sub(r"(?:www[.]|https?://)\s+.*?(?= pr click)","[LINK]",t,flags=re.I)
 t=re.sub(r'(?:www\.|https?://)\S+','[LINK]',t,flags=re.I)
 return re.sub(r'\d','#',t)
w=openpyxl.Workbook();s=w.active
s.append(['ID','Raw_text','Labels','Source_Type','Normalized_text'])
for i,t,y,g,u in a:s.append([i,clean(t),y,g,clean(u)])
w.save('sms.xlsx')
