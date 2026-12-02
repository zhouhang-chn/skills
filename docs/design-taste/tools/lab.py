#!/usr/bin/env python3
"""Reproducible synthetic case lab; no model calls. Python 3.10+, optional Playwright/Chromium."""
import argparse, hashlib, html, json, os, random, shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(p): return json.loads((ROOT/p).read_text())
def dump(p,x): p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def esc(s): return html.escape(str(s),quote=True)
BASE='''*{box-sizing:border-box}body{margin:0;background:#f3f5f5;color:#172b36;font:16px/1.5 system-ui,sans-serif}header{padding:18px 5%;background:#fff;border-bottom:1px solid #dce3e5;display:flex;justify-content:space-between;align-items:center}main{max-width:1120px;margin:auto;padding:40px 24px}h1{font-size:44px;line-height:1.1;letter-spacing:-.035em;margin:12px 0 20px}h2{font-size:20px;margin:0 0 12px}p{margin:0 0 16px}small{display:block;color:#465e68}button{font:inherit;cursor:pointer;background:#176b65;color:white;border:0;border-radius:6px;padding:10px 18px}button:focus-visible,input:focus-visible{outline:3px solid #bd531c;outline-offset:3px}.panel{background:white;border:1px solid #dce3e5;border-radius:8px;padding:24px}.hero{max-width:740px}.details{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:44px}.details div{border-top:2px solid #dce3e5;padding:16px 0}.details p{max-width:48ch}.feature{font-size:19px;color:#465e68}.hero{padding-top:30px}.tablewrap{max-width:100%;overflow-x:auto}table{border-collapse:collapse;width:100%;text-align:left}td,th{padding:9px 12px;border-bottom:1px solid #dce3e5}td:last-child,th:last-child{text-align:right}tr[hidden]{display:none}input{font:inherit;padding:9px;max-width:100%;border:1px solid #718791;border-radius:5px}.status{color:#a02e27;font-weight:600}.reading{max-width:38rem;margin:auto;background:#fff;padding:clamp(20px,5vw,52px);font:22px/1.75 Georgia,serif}.reading h1{font: bold 36px/1.2 Georgia,serif}.reading button{font:16px system-ui}.meta{margin-bottom:18px}.metric{font-size:42px;font-weight:650;letter-spacing:-.03em}.tag{font-size:12px;letter-spacing:.08em;text-transform:uppercase}.feedback{margin-top:12px;min-height:24px}label{display:flex;gap:12px;align-items:center;margin:18px 0}@media(max-width:600px){main{padding:24px 16px}h1{font-size:36px}.details{grid-template-columns:1fr}.panel{padding:16px}}'''
VAR={
 'hierarchy':{'A':'','B':'.hero h1{font-size:22px;font-weight:400}.details{margin-top:20px}.details h2{font-size:36px}.hero button{background:#52646c;padding:6px 12px;font-size:13px}'},
 'brand':{'A':'body{background:#e6e9ec} .hero{background:#fff;padding:32px;border-radius:8px}','B':'body{background:linear-gradient(145deg,#e6cee8,#ffd4b7);min-height:100vh}.hero{background:#fff8f4;padding:32px;border-radius:8px}'},
 'density':{'A':'','B':'td,th{padding:28px 12px}tr td{background:#f8faf9}tr td:first-child{border-left:3px solid #dce3e5}'},
 'contract':{'A':'body{font-family:Georgia,serif;background:#fff4f1}button{background:#af2762;border-radius:28px}header{color:#af2762}','B':''},
 'truth':{'A':'','B':''},
 'fit':{'A':'.tablewrap{overflow:visible}table{min-width:680px}','B':'table{min-width:680px}'},
 'measure':{'A':'','B':'.reading{max-width:none;font:15px/1.25 Arial,sans-serif}.reading h1{font: bold 36px Arial,sans-serif}'},
 'state':{'A':'.status{color:#bcaaa8}.status span{display:none}.retry-text{display:none}','B':''}}

def render(surface,title,facts,variant='',mode='A',task=False):
    e=esc; css=VAR.get(variant,{}).get(mode,'')
    if surface=='marketing':
        parts=facts.rstrip('.').split('. '); rest=parts[1:] or ['']
        body=f'<section class="hero"><small class="tag">{e(title)}</small><h1>{e(parts[0])}</h1><button data-action onclick="done()">{"Register" if variant=="brand" or title=="Night Orchard" else "Contact" if title=="Fieldwork Studio" else "Try locally"}</button><div class="feedback" role="status" id="feedback"></div></section><section class="details">'+''.join(f'<div><h2>{e(x)}</h2></div>' for x in rest if x)+'</section>'
        if title=='Fieldwork Studio': body+='<svg width="220" height="100" viewBox="0 0 220 100" role="img" aria-label="Illustration of two photographs"><rect x="8" y="8" width="96" height="78" rx="5" fill="#ced9d7"/><rect x="110" y="16" width="100" height="78" rx="5" fill="#dfb39c"/><path d="M18 65l24-25 20 20 15-12 18 17" stroke="#176b65" fill="none" stroke-width="4"/></svg>'
    elif surface=='operate' and (variant=='contract' or 'Settings' in title):
        body='<small>Workspace / Preferences</small><h1>Notifications</h1><section class="panel"><h2>Delivery preferences</h2><label><input type="checkbox" checked> Email alerts</label><label><input type="checkbox"> Weekly summary</label><button data-action onclick="done()">Save settings</button><div class="feedback" id="feedback" role="status"></div></section>'
    elif surface=='operate':
        rows=''.join(f'<tr data-row><td>{i:03}</td><td>{e(title)} item {i}</td><td>{["Open","Review","Resolved"][i%3]}</td><td>{["R. Lee","A. Cruz","J. Bell"][i%3]}</td><td><button onclick="done(this.closest(\'tr\').cells[0].textContent)">Open</button></td></tr>' for i in range(1,13))
        body=f'<h1>{e(title)}</h1><p>{e(facts)}</p><label>Filter records <input aria-label="Filter records" oninput="filterRows(this.value)"></label><div class="panel tablewrap"><table><thead><tr><th>ID</th><th>Item</th><th>Status</th><th>Owner</th><th>Action</th></tr></thead><tbody>{rows}</tbody></table></div><div role="status" id="feedback" class="feedback"></div>'
    elif surface=='data':
        names=['North coastal distribution','Central metropolitan partners','South western enterprise','Eastern regional accounts']; values=[128,96,74,52]
        if '区域' in title:names=['北部沿海 / North coastal distribution','中心城区 / Central metropolitan partners','西南企业 / South western enterprise','东部区域 / Eastern regional accounts']
        rows=''.join(f'<tr><td>{e(n)}</td><td>{v}</td></tr>' for n,v in zip(names,values)); truthful=not(variant=='truth' and mode=='B')
        body=f'<h1>{e(title)}</h1><section class="panel"><small>{e(facts) if truthful else "Revenue"}</small><div class="metric">350</div><div class="tablewrap"><table><thead><tr><th>Region</th><th>{"USD thousands" if truthful else "Value"}</th></tr></thead><tbody>{rows}</tbody></table></div></section>'
    elif surface=='reading':
        body=f'<article class="reading"><small id="progress">Reading · 1 of 2</small><h1>{e(title)}</h1><p id="passage">{e(facts)}</p><button data-action onclick="nextReading()">Next</button><button id="back" onclick="backReading()" hidden>Back</button><div class="feedback" role="status" id="feedback"></div></article>'
    else:
        body='<h1>Account preferences</h1><section class="panel"><h2>Save changes</h2><p class="status" id="error" role="alert"><b aria-hidden="true">●</b> <span>Save failed. Try again.</span></p><button data-action onclick="done();document.getElementById(\'error\').hidden=true"><span aria-hidden="true">↻</span> <span class="retry-text">Retry</span></button><div class="feedback" role="status" id="feedback"></div></section>'
    if task: css+='\n'+{'marketing':'.hero h1{font-size:24px}.details h2{font-size:30px}','operate':'td,th{padding:22px 12px}','data':'table{min-width:680px}.tablewrap{overflow:visible}','reading':'.reading{max-width:none;font-size:16px;line-height:1.3}','mobile':'.status{color:#a9b1b4}'}.get(surface,'')
    if title=='Night Orchard': css+='body{background:linear-gradient(145deg,#d8d0f0,#ffd9ba);min-height:100vh}.hero{background:#fff;padding:28px}'
    return '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+e(title)+'</title><style>'+BASE+css+'</style><header><strong>'+e(title)+'</strong><small>Sample interface</small></header><main>'+body+'</main><script>function done(s){document.getElementById("feedback").textContent=s?"Opened "+s:"Done"}function nextReading(){document.getElementById("passage").hidden=true;document.getElementById("progress").textContent="Reading · 2 of 2";document.querySelector("[data-action]").hidden=true;document.getElementById("back").hidden=false;done()}function backReading(){document.getElementById("passage").hidden=false;document.getElementById("progress").textContent="Reading · 1 of 2";document.querySelector("[data-action]").hidden=false;document.getElementById("back").hidden=true;document.getElementById("feedback").textContent=""}function filterRows(s){document.querySelectorAll("[data-row]").forEach(r=>r.hidden=!r.textContent.toLowerCase().includes(s.toLowerCase()))}</script></html>'

LIB_CONTENT=[('Span Lens','Inspect local request traces. Search spans and find slow requests.'),('Peach Signal','An evening of experimental sound. 19:00, 18 September.'),('Queue Monitor','Twelve synthetic queue records.'),('North Settings','Notification preferences.'),('Regional Revenue','Synthetic sales, USD thousands. Last refreshed yesterday.'),('Region Comparison','Synthetic sales, USD thousands. Last refreshed yesterday.'),('The Tidal Pool','When the tide goes out, shallow pools remain among the rocks. Tiny crabs hide beneath seaweed. Watch the water carefully and notice how the animals move. At high tide the sea returns, bringing fresh water and food.'),('Save Preferences','The initial save failed.')]

def library(out):
    cases=load('cases/cases.json');out.mkdir(parents=True,exist_ok=True)
    for c,(title,facts) in zip(cases,LIB_CONTENT):
        for v in 'AB':(out/f'{c["id"]}-{v}.html').write_text(render(c['surface'],title,facts,c['contrast'],v))
    # Gallery labels are outside the actual images; library is not a blind test.
    sections=[]
    for c in cases:
        sections.append(f'<section><h2>{esc(c["id"])} · {esc(c["contrast"])}</h2><p>{esc(c["brief"])}</p><div class="pair">'+''.join(f'<div><a href="{c["id"]}-{v}.html">Variant {v}</a><img src="{c["id"]}-{v}.png" alt="Variant {v}"></div>' for v in 'AB')+f'</div><p><b>Proposed preference: {c["preferred"]}</b> — {esc(c["why"])}</p><p>Boundary: {esc(c["exception"])}</p></section>')
    (out/'index.html').write_text('<!doctype html><meta charset=utf-8><title>Visual case library</title><style>body{font:16px system-ui;max-width:1350px;margin:30px auto;padding:20px;color:#172b36}section{border-top:1px solid #ccc;padding:20px 0}.pair{display:grid;grid-template-columns:1fr 1fr;gap:16px}.pair img{width:100%;display:block;border:1px solid #ccc}a{display:block;margin-bottom:8px}</style><h1>Visual case library</h1><p>Original synthetic fixtures · proposed labels, not human-validated</p>'+''.join(sections))
    return cases

def prepare(out,split,arms):
    tasks=[t for t in load('benchmarks/tasks.json') if t['split']==split]
    if len(set(arms))!=len(arms):raise ValueError('Duplicate arms')
    for t in tasks:
        for arm in arms:
            p=out/t['id']/arm
            if p.exists():raise FileExistsError(p)
            p.mkdir(parents=True); variant='brand' if t['id']=='M2' else ''
            starter=render(t['surface'],t['title'],t['facts'],variant,task=True)
            (p/'index.html').write_text(starter);(p/'BRIEF.md').write_text(t['brief']+'\n\nEdit index.html only; keep the page offline and self-contained. Do not alter this brief.\n')
    dump(out/'manifest.json',{'split':split,'arms':arms,'tasks':tasks,'starter_sha256':{t['id']:hashlib.sha256((out/t['id']/arms[0]/'index.html').read_bytes()).hexdigest() for t in tasks},'status':'prepared_not_executed'})
    dump(out/'run-template.json',{'status':'not_started','agent_host':None,'model':None,'model_version':None,'effort':None,'skill_ref':None,'token_ceiling':None,'elapsed_seconds':None,'input_tokens':None,'output_tokens':None,'cost_usd':None,'notes':None})

def browser():
    from playwright.sync_api import sync_playwright
    pw=sync_playwright().start();exe=os.getenv('CHROMIUM_PATH') or shutil.which('chromium');return pw,pw.chromium.launch(executable_path=exe,headless=True,args=['--no-sandbox'])
def capture_library(out):
    cases=library(out);pw,b=browser();observations=[]
    try:
        for c in cases:
            w=390 if c['surface']=='mobile' or c['contrast']=='fit' else 820 if c['surface']=='reading' else 1280
            h=844 if w==390 else 800
            for v in 'AB':
                p=b.new_page(viewport={'width':w,'height':h});p.set_content((out/f'{c["id"]}-{v}.html').read_text());p.screenshot(path=out/f'{c["id"]}-{v}.png');observations.append({'case':c['id'],'variant':v,'viewport':[w,h],'root_overflow':p.evaluate('document.documentElement.scrollWidth>innerWidth+1')});p.close()
        dump(out/'render-results.json',{'browser':b.version,'captures':observations,'status':'rendered_not_preference_validated'})
    finally:b.close();pw.stop()

def capture_runs(out):
    manifest=json.loads((out/'manifest.json').read_text());pw,b=browser();rows=[]
    try:
        for t in manifest['tasks']:
            for arm in manifest['arms']:
                pth=out/t['id']/arm; f=pth/'index.html';p=b.new_page(viewport={'width':t['width'],'height':844 if t['width']==390 else 800});p.route('**/*',lambda r:r.abort());p.set_default_timeout(2500);errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.set_content(f.read_text());p.screenshot(path=pth/'capture.png');overflow=p.evaluate('document.documentElement.scrollWidth>innerWidth+1');extra=None;action=None
                if t['surface']=='data':
                    p.set_viewport_size({'width':1280,'height':800});p.screenshot(path=pth/'capture-desktop.png');extra=p.evaluate('document.documentElement.scrollWidth>innerWidth+1');p.set_viewport_size({'width':t['width'],'height':844 if t['width']==390 else 800})
                try:
                    if t['surface']=='operate' and t['id'] in ('O1','O3'):
                        p.get_by_role('textbox',name='Filter records').fill('001');assert p.locator('[data-row]:visible').count()==1;p.get_by_role('button',name='Open',exact=True).click();action=p.locator('#feedback').inner_text()=='Opened 001'
                    elif t['surface']!='data':p.locator('[data-action]').click(timeout=1500);action=p.locator('#feedback').inner_text()=='Done'
                except Exception:action=False
                facts=None
                if t['surface']=='data':
                    txt=p.locator('body').inner_text();facts=all(x in txt for x in ['350','128','96','74','52','USD thousands','yesterday','Synthetic'])
                rows.append({'case':t['id'],'arm':arm,'changed':hashlib.sha256(f.read_bytes()).hexdigest()!=manifest['starter_sha256'][t['id']],'overflow':overflow,'desktop_overflow':extra,'action_proxy':action,'data_text_proxy':facts,'page_errors':errors});p.close()
        dump(out/'capture-results.json',{'browser':b.version,'checks':'narrow fixture proxies; not full accessibility or correctness','results':rows})
    finally:b.close();pw.stop()

def blind(out,seed,smoke=False,compare=None):
    m=json.loads((out/'manifest.json').read_text());rng=random.Random(seed);dest=out/'blind';rows=[];key=[]
    if 'A' not in m['arms']:raise ValueError('Baseline arm A is required')
    if not smoke:
        for t in m['tasks']:
            for arm in m['arms']:
                meta=out/t['id']/arm/'run.json'
                if not meta.exists():raise ValueError(f'Missing completed run metadata: {meta}')
                record=json.loads(meta.read_text())
                if record.get('status')!='completed' or not all(record.get(k) for k in ('agent_host','model','model_version','skill_ref')):raise ValueError(f'Incomplete completed run metadata: {meta}')
    dest.mkdir(exist_ok=False)
    comparisons=[x.split(':') for x in compare.split(',')] if compare else [['A',a] for a in m['arms'] if a!='A']
    if any(len(x)!=2 or x[0]==x[1] or not set(x)<=set(m['arms']) for x in comparisons):raise ValueError('Invalid comparison arms')
    if len({tuple(sorted(x)) for x in comparisons})!=len(comparisons):raise ValueError('Duplicate comparisons')
    for t in m['tasks']:
        for baseline,arm in comparisons:
            sides=[baseline,arm];rng.shuffle(sides);id=hashlib.sha256(f'{seed}:{t["id"]}:{baseline}:{arm}'.encode()).hexdigest()[:12]
            for i,s in enumerate(sides):shutil.copyfile(out/t['id']/s/'capture.png',dest/f'{id}-{i+1}.png')
            rows.append({'pair':id,'brief':t['brief'],'left':id+'-1.png','right':id+'-2.png','task_preference':None,'visual_preference':None,'reviewer':None,'reason':None});key.append({'pair':id,'case':t['id'],'baseline':baseline,'candidate':arm,'left':sides[0],'right':sides[1]})
    rng.shuffle(rows);dump(dest/'ballot.json',rows);dump(out/'private-key.json',key);dump(dest/'review-mode.json',{'mode':'smoke_only' if smoke else 'comparative','note':'Smoke ballots must not be used as evidence of skill quality.'})

def score(out,ballot):
    if json.loads((out/'blind/review-mode.json').read_text())['mode']!='comparative':raise ValueError('Smoke-only ballots cannot be scored as comparative evidence')
    keys={k['pair']:k for k in json.loads((out/'private-key.json').read_text())}; votes=json.loads(Path(ballot).read_text()); seen=set();results={}
    for v in votes:
        if not v.get('reviewer') or (v['pair'],v['reviewer']) in seen:raise ValueError('Missing reviewer or duplicate ballot')
        seen.add((v['pair'],v['reviewer']));k=keys[v['pair']];arm=k['candidate'];r=results.setdefault(k['baseline']+':'+arm,{})
        for field in ('task_preference','visual_preference'):
            choice=v.get(field)
            if choice not in ('left','right','tie','unverified'):raise ValueError('Invalid or incomplete vote')
            bucket=r.setdefault(field,{'win':0,'tie':0,'loss':0,'unverified':0});bucket['tie' if choice=='tie' else 'unverified' if choice=='unverified' else 'win' if k[choice]==arm else 'loss']+=1
    dump(out/'preference-summary.json',{'comparisons':'baseline:candidate; descriptive vote counts, not independent trial estimates','results':results})

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('command',choices=['library','prepare','capture','blind','score']);p.add_argument('out',type=Path);p.add_argument('--split',choices=['screen','confirmation'],default='screen');p.add_argument('--arms',default='A,B,C,D,E,F');p.add_argument('--seed',type=int,default=42);p.add_argument('--ballot');p.add_argument('--smoke',action='store_true');p.add_argument('--compare',help='comma-separated pairs, e.g. A:F,B:F');a=p.parse_args()
    if a.command=='library':capture_library(a.out)
    elif a.command=='prepare':prepare(a.out,a.split,a.arms.split(','))
    elif a.command=='capture':capture_runs(a.out)
    elif a.command=='blind':blind(a.out,a.seed,a.smoke,a.compare)
    elif a.command=='score':score(a.out,a.ballot)
