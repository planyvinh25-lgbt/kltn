import docx,glob,json,re,sys
f=glob.glob('../Bài kiểm tra*.docx')[0]
d=docx.Document(f)
ans={}
for t in d.tables:
    if t.rows[0].cells[0].text.strip()=='Câu' and t.rows[0].cells[1].text.strip()=='Đáp án':
        for r in t.rows[1:]:
            c=[x.text.strip() for x in r.cells]
            ans[int(c[0])]=dict(a=[x.strip() for x in c[1].split(',')],e=c[2],iso=c[3])
qs=[];sec=None;cur=None
for p in d.paragraphs:
    s=p.text.strip()
    if not s: continue
    m=re.match(r'Phần ([A-D]) – (.*?) \(câu',s)
    if m: sec=m.group(1)+'|'+m.group(2); continue
    if s.startswith('Đáp án và giải thích'): break
    m=re.match(r'Câu (\d+)\. (.*)',s)
    if m:
        n=int(m.group(1));t=m.group(2)
        multi=t.startswith('(Chọn tất cả đáp án đúng)')
        t=t.replace('(Chọn tất cả đáp án đúng)','').strip()
        cur=dict(n=n,sec=sec.split('|')[0],secName=sec.split('|')[1],q=t,multi=multi,opts=[])
        qs.append(cur);continue
    m=re.match(r'^([A-F])\. (.*)',s)
    if m and cur: cur['opts'].append([m.group(1),m.group(2)])
for q in qs: q.update(ans[q['n']])
assert len(qs)==25 and all(q['opts'] and q['a'] for q in qs)
assert all(q['multi']==(len(q['a'])>1) for q in qs), [q['n'] for q in qs if q['multi']!=(len(q['a'])>1)]
print(sum(q['multi'] for q in qs),'multi')
json.dump(qs,open('questions.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
import os
DEPTS=['Phát triển phần mềm','Đảm bảo chất lượng','Bảo mật','Kỹ thuật trí tuệ nhân tạo','Phòng Sản phẩm/Dự án','Phòng Hành chính Nhân sự']
ENDPOINT=os.environ.get('ENDPOINT','').strip()
t=open('template.html',encoding='utf-8').read()
t=t.replace('/*DATA*/',json.dumps(qs,ensure_ascii=False)).replace('/*DEPTS*/[]',json.dumps(DEPTS,ensure_ascii=False)).replace("''/*ENDPOINT*/",json.dumps(ENDPOINT))
open('bai-kiem-tra-bao-mat.html','w',encoding='utf-8').write(t)
key=[''.join(sorted(q['a'])) for q in sorted(qs,key=lambda q:q['n'])]
gs=open('apps-script-template.gs',encoding='utf-8').read().replace('/*KEY*/[]',json.dumps(key)).replace('/*DEPTS*/[]',json.dumps(DEPTS,ensure_ascii=False))
open('apps-script-bang-xep-hang.gs','w',encoding='utf-8').write(gs)
print('built',('endpoint set' if ENDPOINT else 'chế độ thử (chưa có ENDPOINT)'))
