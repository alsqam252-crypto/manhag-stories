# python3 tools/make_pdf_u3p1.py  -> story-u3p1.pdf (numbered story in the prompt's format)
import re,json,html,os,sys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
sys.path.insert(0,R+'tools')
s=open(R+'u3p1.js',encoding='utf-8').read()
D=json.loads(s[len('const D8='):s.index(';\nconst PQ8')])
e=html.escape
def en(t):return re.sub(r'\+\+(.+?)\+\+',r'<span class="x">\1</span>',re.sub(r'\*\*(.+?)\*\*',r'<b class="g">\1</b>',e(t)))
def ar(t):return re.sub(r'\+\+(.+?)\+\+',r'<span class="x">\1</span>',re.sub(r'\*\*(.+?)\*\*',r'<b class="g">\1</b>',e(t)))
n=0;body=''
for p in D['story']:
    body+=f'<div class="ph"><span class="k">{e(p["kind"])}: {e(p["title"])}</span><span class="pe">{e(p["en"])}</span></div>'
    for r in p['s']:
        n+=1
        note=f' <span class="nt">({e(r[2])})</span>' if r[2] else ''
        body+=f'<div class="s"><span class="n">{n}</span><div class="en">{en(r[0])}</div><div class="ar">{ar(r[3])}{note}</div></div>'
ex=[g for g in D['vocab'] if g.get('extra')][0]['w']
cells=''.join(f'<div class="c"><span class="ce">{e(a)}</span><span class="ca">{e(b)}</span></div>' for a,b in ex)
css='''@page{size:A4;margin:14mm 13mm}body{font-family:"DejaVu Sans",sans-serif;font-size:11.5pt;color:#1f2937}
h1{text-align:center;margin:0 0 2mm;font-size:20pt}.sub{text-align:center;color:#6b7280;font-size:9.5pt;margin-bottom:2mm}
.lg{text-align:center;font-size:9.5pt;margin-bottom:5mm}.g{color:#047857;font-weight:700}.x{color:#1d4ed8;font-weight:700}
.ph{border-bottom:1px solid #d1d5db;margin:7mm 0 3mm;padding-bottom:1.2mm;display:flex;justify-content:space-between;direction:rtl;break-after:avoid}
.k{font-weight:700;font-size:13.5pt;color:#111827}.pe{color:#6b7280;font-size:9.5pt;direction:ltr}
.s{position:relative;padding:0 7mm 0 0;margin:0 0 3.4mm;break-inside:avoid;direction:ltr}.n{position:absolute;right:0;top:1px;color:#9ca3af;font-size:8.5pt}
.en{direction:ltr;text-align:left;line-height:1.5}.ar{direction:rtl;text-align:right;line-height:1.75;color:#374151;margin-top:.6mm;font-size:11.5pt}
.nt{font-size:8.5pt;color:#6b7280}.cl{margin-top:9mm;break-before:avoid}.cl h2{border-bottom:1px solid #d1d5db;padding-bottom:1.5mm;margin:0 0 3mm;direction:rtl}
.gr{display:grid;grid-template-columns:repeat(3,1fr);gap:1.5mm 5mm;direction:ltr}.c{display:flex;justify-content:space-between;gap:3mm;border-bottom:1px dotted #e5e7eb;padding:.8mm 0;font-size:10pt}
.ce{color:#1d4ed8;font-weight:700}.ca{color:#92400e;direction:rtl;text-align:right}'''
doc=f'<!doctype html><html lang="en"><meta charset="utf-8"><style>{css}</style><h1>{e("Protect Nature, Protect Future")}</h1><div class="sub">Climate Justice and Global Activism · Unit 3 · Part 1 · قصص المنهج</div><div class="lg"><b class="g">الأخضر</b>: كلمات الدرس ومرادفاتها ومتضاداتها · <span class="x">الأزرق</span>: كلمات مضافة</div>{body}<div class="cl"><h2>كلودات</h2><div class="gr">{cells}</div></div></html>'
open('/tmp/u3p1.html','w',encoding='utf-8').write(doc)
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch();pg=b.new_page();pg.goto('file:///tmp/u3p1.html');pg.pdf(path=R+'story-u3p1.pdf',format='A4',print_background=True,display_header_footer=True,header_template='<span></span>',footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#9ca3af"><span class="pageNumber"></span></div>',margin={'top':'14mm','bottom':'14mm','left':'13mm','right':'13mm'});b.close()
print('ok',n)
