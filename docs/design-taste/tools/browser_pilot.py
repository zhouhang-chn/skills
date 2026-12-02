"""Synthetic smoke test of three narrow browser checks, not aesthetic quality or accessibility certification.
Requires playwright and installed Chromium. No external network, no upstream skill execution.
"""
from pathlib import Path
import json, os, shutil
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
# Cases manually authored and deliberately simple. Expected labels independent of actual check outputs.
CASES=[
('text_pass','<p style="color:#222;background:#fff">Readable text</p>',[]),
('text_fail','<p style="color:#ccc;background:#fff">Low contrast</p>',['C13']),
('dark_pass','<p style="color:#eee;background:#151515">Dark interface</p>',[]),
('dark_fail','<p style="color:#333;background:#222">Dark unreadable</p>',['C13']),
('button_pass','<button>Save changes</button>',[]),
('button_fail','<button><svg width="20" height="20" aria-hidden="true"><circle cx="10" cy="10" r="8"/></svg></button>',['C14']),
('button_aria','<button aria-label="Close"><svg aria-hidden="true"></svg></button>',[]),
('button_labelledby','<span id="s">Open options</span><button aria-labelledby="s"><svg aria-hidden="true"></svg></button>',[]),
('overflow_fail','<div style="width:900px">Unintended wide block</div>',['C16']),
('responsive_pass','<div style="width:100%;max-width:900px">Fits</div>',[]),
('local_scroll_pass','<div style="width:100%;overflow:auto"><div style="width:900px">Wide table proxy</div></div>',[]),
('multiple_fail','<p style="color:#ccc;background:#fff">Weak contrast</p><button></button><div style="width:900px">Wide</div>',['C13','C14','C16'])]
JS='''() => {
let findings=[]; const rgb=s=>s.match(/^rgb\\((\\d+),\\s*(\\d+),\\s*(\\d+)\\)$/)?.slice(1).map(Number); const lum=c=>c.map(v=>v/255).map(x=>x<=.04045?x/12.92:((x+.055)/1.055)**2.4).reduce((a,v,i)=>a+v*[.2126,.7152,.0722][i],0);
for(const p of document.querySelectorAll('p')) {const s=getComputedStyle(p),f=rgb(s.color),b=rgb(s.backgroundColor);if(f&&b&&p.textContent.trim()){const x=lum(f),y=lum(b);if((Math.max(x,y)+.05)/(Math.min(x,y)+.05)<4.5)findings.push('C13')}}
for(const b of document.querySelectorAll('button')){const ref=b.getAttribute('aria-labelledby');const name=(ref?ref.split(/\\s+/).map(id=>document.getElementById(id)?.textContent||'').join(' '):'')||b.getAttribute('aria-label')||b.innerText||b.getAttribute('title')||'';if(!name.trim())findings.push('C14')}
if(document.documentElement.scrollWidth>innerWidth+1)findings.push('C16');return [...new Set(findings)].sort();}'''
results=[]
with sync_playwright() as pw:
    executable=os.getenv('CHROMIUM_PATH') or shutil.which('chromium') or shutil.which('google-chrome')
    browser=pw.chromium.launch(executable_path=executable,headless=True,args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844})
    for id,html,expected in CASES:
        page.set_content('<!doctype html><html><head><style>body{margin:0;font:16px Arial}*{box-sizing:border-box}</style></head><body>'+html+'</body></html>')
        actual=page.evaluate(JS)
        results.append({'id':id,'expected':sorted(expected),'actual':actual,'match':sorted(expected)==actual})
    version=browser.version
    browser.close()
report={'type':'synthetic browser smoke test (not a comparison of design skills)','browser':version,'viewport':[390,844],'passed':sum(x['match'] for x in results),'total':len(results),'results':results,'limitations':['C13: only 16px paragraph text with explicit opaque RGB foreground and background; no inheritance/compositing/large text.','C14: simplified button-name proxy, not full accessible name computation or keyboard test.','C16: root horizontal overflow only; cannot infer intentional scroll or clipped descendants.','Fixtures hand-selected and not held out; no model-generated UI, preference or competitor performance measurement.']}
(ROOT/'benchmarks/pilot-results.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2))
assert report['passed']==report['total']
