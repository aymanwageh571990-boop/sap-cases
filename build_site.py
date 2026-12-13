#!/usr/bin/env python3
"""Builds index.html, robots.txt, sitemap.xml and 404.html from data.json."""
import json, os, html

BASE = "https://aymanwageh571990-boop.github.io/sap-cases/"
ROOT = os.path.dirname(os.path.abspath(__file__))

records = json.load(open(os.path.join(ROOT, "data.json"), encoding="utf-8"))

sections = []
for r in records:
    if r["sec"] not in sections:
        sections.append(r["sec"])
counts = {}
for r in records:
    counts[r["sec"]] = counts.get(r["sec"], 0) + 1

SITE_NAME = "مشاكل وحلول منظومة SAP"
SITE_DESC = ("207 مشكلة وحل في منظومة الأعمال الضريبية المتكاملة SAP لبوابة الممول، "
             "بخطوات الحل ورقم الصفحة في دليل المصلحة. ابحث بالكلمة واقرأ الحل فورًا.")
EYEBROW = "بوابة الممول · منظومة الأعمال الضريبية المتكاملة"
SOURCE_NOTE = "المصدر: دليل منظومة SAP — بوابة الممول، 185 صفحة."

def e(s):
    return html.escape(s, quote=True)

CSS = r"""
:root{--ink:#0d1014;--paper:#fff;--muted:#5c6470;--blue:#0f3d8c;--blue-2:#1c56b8;--blue-soft:#e9eefb;--blue-pale:#f4f7fe;--red:#c62828;--red-soft:#fdf3f3;--line:#e3e7ef;--bg:#f5f6f9;--radius:14px}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font-family:system-ui,-apple-system,"Segoe UI",Tahoma,"Noto Naskh Arabic","Noto Sans Arabic",Arial,sans-serif;line-height:1.7;font-size:16px}
a{color:var(--blue-2)}
.wrap{max-width:1140px;margin:0 auto;padding:0 16px}
.band{background:var(--ink);color:#fff;padding:20px 0 18px;border-bottom:4px solid var(--red)}
.band .eyebrow{color:#9db6f5;font-size:.78rem;margin:0 0 6px}
.band h1{margin:0 0 6px;font-size:1.4rem;line-height:1.45}
.band p.sub{margin:0;color:#c3cad8;font-size:.88rem;max-width:62ch}
.band a{color:#9db6f5;text-decoration:none;font-size:.8rem}
.layout{display:grid;grid-template-columns:280px minmax(0,1fr);gap:20px;padding:18px 0 40px}
aside{min-width:0}
.sections{background:var(--paper);border:1px solid var(--line);border-radius:var(--radius);padding:8px;position:sticky;top:12px}
.sections summary{list-style:none;cursor:pointer;padding:8px;font-size:.9rem;color:var(--blue);font-weight:700;display:flex;justify-content:space-between;align-items:center}
.sections summary::-webkit-details-marker{display:none}
.sections summary .cnt{color:var(--muted);font-weight:400;font-size:.8rem}
.sec-list{margin:4px 0 0;padding:0;list-style:none;max-height:calc(100vh - 190px);overflow:auto}
.sec-btn{display:flex;justify-content:space-between;gap:8px;width:100%;background:none;border:0;border-radius:9px;padding:7px 10px;font:inherit;font-size:.86rem;color:var(--ink);cursor:pointer;text-align:start;position:relative;line-height:1.5}
.sec-btn:hover{background:var(--blue-pale)}
.sec-btn:focus-visible{outline:2px solid var(--blue-2);outline-offset:1px}
.sec-btn[aria-pressed="true"]{background:var(--blue-soft);color:var(--blue);font-weight:700}
.sec-btn[aria-pressed="true"]::after{content:"";position:absolute;inset-inline-start:0;top:6px;bottom:6px;width:3px;background:var(--red);border-radius:2px}
.sec-btn .n{color:var(--muted);font-size:.76rem;font-weight:400}
main{min-width:0}
.searchbar{position:sticky;top:0;z-index:6;background:var(--bg);padding:10px 0 8px;margin:0 0 4px}
.field{display:flex;align-items:center;gap:10px;background:var(--paper);border:2px solid var(--blue);border-radius:12px;padding:9px 13px;box-shadow:0 1px 2px rgba(13,16,20,.04)}
.field:focus-within{box-shadow:0 0 0 4px var(--blue-soft)}
.field svg{flex:0 0 20px;color:var(--blue)}
.field input{flex:1;min-width:0;border:0;outline:0;background:transparent;font:inherit;font-size:1rem;color:var(--ink);padding:2px 0}
.field input::placeholder{color:#9aa3b2}
.field button{flex:0 0 auto;background:var(--blue-soft);border:0;color:var(--blue);font:inherit;font-size:.78rem;border-radius:8px;padding:5px 10px;cursor:pointer}
.field button[hidden]{display:none}
.count{margin:8px 2px 0;font-size:.85rem;color:var(--muted)}
.count b{color:var(--ink)}
.card{background:var(--paper);border:1px solid var(--line);border-radius:var(--radius);padding:15px 16px 12px;margin:0 0 12px}
.card-head{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-bottom:4px;flex-wrap:wrap}
.sec-label{color:var(--blue);font-size:.76rem;font-weight:700}
.page-badge{color:var(--red);background:var(--red-soft);border:1px solid #f2d2d2;border-radius:999px;padding:0 9px;font-size:.73rem;white-space:nowrap}
.card h2{margin:2px 0 8px;font-size:1.02rem;line-height:1.55;font-weight:700}
.steps{list-style:none;margin:0;padding:0;counter-reset:s}
.steps li{display:flex;gap:10px;align-items:flex-start;margin:0 0 6px;font-size:.93rem;color:#20252c;counter-increment:s}
.steps li::before{content:counter(s);flex:0 0 22px;height:22px;border-radius:50%;border:1.5px solid var(--blue);color:var(--blue);font-size:.72rem;display:grid;place-items:center;margin-top:3px;line-height:1}
.kw{margin:8px 0 0;padding-top:7px;border-top:1px dashed var(--line);font-size:.75rem;color:var(--muted)}
.empty{background:var(--paper);border:1px dashed #e2b9b9;border-radius:var(--radius);padding:18px;text-align:center;color:var(--red);font-size:.9rem}
.empty span{display:block;color:var(--muted);font-size:.82rem;margin-top:4px}
footer.foot{border-top:1px solid var(--line);padding:16px 0 28px;color:var(--muted);font-size:.78rem}
.case-page{background:var(--paper);border:1px solid var(--line);border-radius:var(--radius);padding:20px;margin:18px 0 28px}
.backlink{display:inline-block;margin-top:14px;font-size:.85rem;text-decoration:none}
.sr{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0}
@media (max-width:820px){
  .layout{grid-template-columns:1fr;gap:12px;padding-top:12px}
  .sections{position:static}
  .sec-list{max-height:44vh}
  .band h1{font-size:1.18rem}
  .band{padding:16px 0 14px}
  .card{padding:13px 13px 10px}
  .steps li{font-size:.9rem}
}
"""

JS = r"""
(function(){
  var input=document.getElementById('q'),clearBtn=document.getElementById('clear'),
      cards=[].slice.call(document.querySelectorAll('[data-case]')),
      countEl=document.getElementById('count'),emptyEl=document.getElementById('empty'),
      btns=[].slice.call(document.querySelectorAll('.sec-btn')),active='';
  function norm(s){return (s||'').replace(/[\u064B-\u0652\u0670\u0640]/g,'').replace(/[\u0623\u0625\u0622\u0671]/g,'\u0627').replace(/\u0649/g,'\u064A').replace(/\u0629/g,'\u0647').replace(/\u0624/g,'\u0648').replace(/\u0626/g,'\u064A').replace(/[ \t\u00A0]+/g,' ').toLowerCase().trim();}
  cards.forEach(function(c){
    var h=c.querySelector('h2'),kw=c.querySelector('.kw');
    c.dataset.s=norm(c.dataset.sec+' '+(h?h.textContent:'')+' '+c.querySelector('.steps').textContent+' '+(kw?kw.textContent:''));
  });
  function render(){
    var q=norm(input.value),shown=0;
    cards.forEach(function(c){
      var ok=(!q||c.dataset.s.indexOf(q)!==-1)&&(!active||c.dataset.sec===active);
      c.hidden=!ok; if(ok)shown++;
    });
    clearBtn.hidden=!input.value;
    if(!q&&!active){countEl.innerHTML='كل السجلات: <b>'+cards.length+'</b>';}
    else{var p=[];if(q)p.push('عن «'+input.value.trim()+'»');if(active)p.push('في «'+active+'»');
      countEl.innerHTML='نتائج: <b>'+shown+'</b> '+p.join(' ');}
    emptyEl.hidden=shown!==0;
  }
  input.addEventListener('input',render);
  clearBtn.addEventListener('click',function(){input.value='';input.focus();render();});
  btns.forEach(function(b){b.addEventListener('click',function(){
    var sec=b.dataset.sec||'';active=(active===sec)?'':sec;
    btns.forEach(function(x){x.setAttribute('aria-pressed',String((x.dataset.sec||'')===active));});
    render();});});
  var box=document.getElementById('secbox');
  if(box&&window.matchMedia('(max-width: 820px)').matches){box.open=false;}
  render();
})();
"""

SEARCH_ICON = ('<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" fill="none" '
               'stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/>'
               '<path d="M20 20l-3.6-3.6"/></svg>')

def steps_html(steps):
    return "<ol class=\"steps\">" + "".join("<li><span>%s</span></li>" % e(s) for s in steps) + "</ol>"

def card_html(r):
    kw = ('<p class="kw">كلمات مفتاحية: %s</p>' % e(r["kw"])) if r.get("kw") else ""
    return ('<article class="card" data-case data-sec="%s">'
            '<div class="card-head"><span class="sec-label">%s</span>'
            '<span class="page-badge">صفحة %d</span></div>'
            '<h2>%s</h2>%s%s</article>') % (e(r["sec"]), e(r["sec"]), r["page"], e(r["title"]),
                                            steps_html(r["steps"]), kw)

sec_items = "".join(
    '<li><button class="sec-btn" type="button" data-sec="%s" aria-pressed="false">'
    '<span>%s</span><span class="n">%d</span></button></li>' % (e(s), e(s), counts[s])
    for s in sections)

jsonld = {
    "@context": "https://schema.org", "@type": "WebSite", "name": SITE_NAME,
    "alternateName": "دليل مشاكل وحلول منظومة الأعمال الضريبية المتكاملة SAP",
    "url": BASE, "inLanguage": "ar", "description": SITE_DESC,
    "about": "منظومة الأعمال الضريبية المتكاملة SAP — بوابة الممول، مصلحة الضرائب المصرية",
}

page = """<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s — بوابة الممول | منظومة الأعمال الضريبية المتكاملة</title>
<meta name="description" content="%s">
<link rel="canonical" href="%s">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">
<meta property="og:type" content="website">
<meta property="og:locale" content="ar_EG">
<meta property="og:site_name" content="%s">
<meta property="og:title" content="%s — بوابة الممول">
<meta property="og:description" content="%s">
<meta property="og:url" content="%s">
<meta name="twitter:card" content="summary">
<meta name="theme-color" content="#0d1014">
<script type="application/ld+json">%s</script>
<style>%s</style>
</head>
<body>
<header class="band"><div class="wrap">
<p class="eyebrow">%s</p>
<h1>%s</h1>
<p class="sub">%d مشكلة وحل، كل واحدة في سجل لوحدها، بخطوات الحل ورقم الصفحة في دليل الـ185 صفحة.</p>
</div></header>
<div class="wrap"><div class="layout">
<aside>
<details class="sections" id="secbox" open>
<summary>الأقسام <span class="cnt">%d قسم</span></summary>
<ul class="sec-list">%s</ul>
</details>
</aside>
<main>
<div class="searchbar">
<div class="field">
%s
<label for="q" class="sr">ابحث في الحالات</label>
<input id="q" type="search" inputmode="search" autocomplete="off" placeholder="اكتب كلمة أو مشكلة… مثال: أكواد الربط، دمغة، إقرار القيمة المضافة" aria-label="ابحث في الحالات">
<button type="button" id="clear" hidden>مسح</button>
</div>
<p class="count" id="count">كل السجلات: <b>%d</b></p>
</div>
<div id="results">%s</div>
<div class="empty" id="empty" hidden>ما فيش نتائج مطابقة لهذا البحث.<span>جرّب كلمة أقصر أو امسح فلتر القسم.</span></div>
</main>
</div></div>
<footer class="foot"><div class="wrap">%s</div></footer>
<script>%s</script>
</body></html>
""" % (e(SITE_NAME), e(SITE_DESC), BASE, e(SITE_NAME), e(SITE_NAME), e(SITE_DESC), BASE,
       json.dumps(jsonld, ensure_ascii=False), CSS, e(EYEBROW), e(SITE_NAME), len(records),
       len(sections), sec_items, SEARCH_ICON, len(records),
       "".join(card_html(r) for r in records), e(SOURCE_NOTE), JS)

open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(page)

open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    '<url><loc>' + BASE + '</loc><changefreq>weekly</changefreq><priority>1.0</priority></url>\n'
    '</urlset>\n')

open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8").write(
    "User-agent: *\nAllow: /\n\nSitemap: " + BASE + "sitemap.xml\n")

open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8").write(
    """<!doctype html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>الصفحة غير موجودة — %s</title><meta name="robots" content="noindex">
<style>%s</style></head>
<body><header class="band"><div class="wrap"><p class="eyebrow">%s</p><h1>الصفحة غير موجودة</h1>
<p class="sub">الرابط اللي فتحته مش موجود.</p></div></header>
<div class="wrap"><div class="case-page"><p>يمكن اللينك قديم أو مكتوب غلط.</p>
<a class="backlink" href="%s">→ رجوع لدليل المشاكل والحلول</a></div></div></body></html>
""" % (e(SITE_NAME), CSS, e(EYEBROW), BASE))

print("built", len(records), "cases,", len(sections), "sections")
