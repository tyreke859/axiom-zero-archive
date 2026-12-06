import zipfile, re, csv, xml.etree.ElementTree as ET
ns={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
z=zipfile.ZipFile('ua2020.xlsx')
ss=[]
if 'xl/sharedStrings.xml' in z.namelist():
    for si in ET.fromstring(z.read('xl/sharedStrings.xml')).findall('m:si',ns):
        ss.append(''.join(t.text or '' for t in si.iter('{%s}t'%ns['m'])))
sheet=[n for n in z.namelist() if n.startswith('xl/worksheets/sheet')][0]
root=ET.fromstring(z.read(sheet))
def col(ref):
    c=re.match(r'[A-Z]+',ref).group(); v=0
    for ch in c: v=v*26+ord(ch)-64
    return v-1
rows=[]
for r in root.iter('{%s}row'%ns['m']):
    out={}
    for c in r.findall('m:c',ns):
        v=c.find('m:v',ns); t=c.get('t')
        if v is None:
            is_=c.find('m:is',ns); val=''.join(x.text or '' for x in is_.iter('{%s}t'%ns['m'])) if is_ is not None else ''
        else: val=ss[int(v.text)] if t=='s' else v.text
        out[col(c.get('r'))]=val
    rows.append([out.get(i,'') for i in range(max(out)+1)] if out else [])
w=csv.writer(open('ua2020.csv','w',newline=''))
for r in rows: w.writerow(r)
print(len(rows)); print(rows[:3])
