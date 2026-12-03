"""Genera los documentos de tokenización de realto (HTML listo para imprimir a PDF).

Uso, desde la raíz del repo:
    python3 docs/tokenizacion/src/build.py

Escribe docs/tokenizacion/informe-tokenizacion-realto.html y
docs/tokenizacion/roadmap-tokenizacion-inmuebles.html. El PDF se exporta desde
ese HTML (ver docs/tokenizacion/README.md).
"""
import re,html,os,json

# Fecha de corte de los datos: se cambia acá y se refleja en ambos documentos.
CORTE='24/09/2026'

SRC=os.path.dirname(os.path.abspath(__file__))
OUT=os.path.dirname(SRC)
def R(n): return open(os.path.join(SRC,n),encoding='utf-8').read()
fonts=R('fonts.css')
css=R('base.css')
diagrams=R('diagrams.css')
js=R('charts.js')
paper=R('paper.css')
EXTRA='''
.example{border:1px solid rgba(229,178,74,.3);border-radius:var(--radius-lg);background:var(--bg-1);padding:18px 20px;margin:24px 0;display:grid;gap:10px}
.example__k{font-family:var(--font-mono);font-size:10.5px;letter-spacing:.1em;text-transform:uppercase;color:var(--brand);margin:0}
.example h4{margin:0;font-family:var(--font-display);font-size:1.2rem;font-weight:700;line-height:1.25}
.example p{margin:0;font-size:var(--text-sm)}
.cases .example{margin:0}
.box{width:16px;height:16px;border:1.5px solid var(--border-strong);border-radius:4px;display:inline-block;margin-top:2px}
sup.fn{font-family:var(--font-mono);font-size:.62em;color:var(--brand);margin-left:1px;vertical-align:super;line-height:0}
.case__src sup.fn{font-size:.8em}
.notes{list-style:none;padding:14px 0 0;margin:28px 0 0;border-top:1px solid var(--border);display:grid;gap:4px;max-width:none;break-inside:auto}
.notes__k{font-family:var(--font-mono);font-size:10px;letter-spacing:.12em;text-transform:uppercase;color:var(--text-muted);margin:0 0 4px}
.notes li{display:grid;grid-template-columns:22px 1fr;gap:6px;font-size:9.5px;line-height:1.4;color:var(--text-muted);margin:0;break-inside:avoid}
.notes li span{font-family:var(--font-mono);color:var(--brand)}

.flow--6{grid-template-columns:repeat(3,1fr)!important;gap:10px}
.faq{display:grid;grid-template-columns:1fr;gap:0}
.faq > div{padding:14px 0;border-bottom:1px solid var(--border);break-inside:avoid}
.faq h4{margin:0 0 6px;font-family:var(--font-display);font-size:1.1rem;font-weight:700;color:var(--text-primary)}
.faq p{margin:0;font-size:var(--text-base)}

/* ---------- aperturas de capítulo ---------- */
.step-open{display:flex;align-items:center;gap:18px;margin:0 0 14px;padding-bottom:16px;border-bottom:1px solid var(--border)}
.step-num{font-family:var(--font-display);font-style:italic;font-weight:700;font-size:4.2rem;line-height:.9;color:var(--brand);min-width:1.1em;letter-spacing:-.02em}
.step-num--roman{font-size:3.4rem;font-style:normal;min-width:1.6em}
.step-open--alt .step-num{color:var(--text-secondary)}
.step-meta{display:grid;gap:8px}
.step-meta .ch__label{margin:0}
.step-title{margin:0;font-family:var(--font-mono);font-size:var(--text-xs);letter-spacing:.14em;text-transform:uppercase;color:var(--text-muted)}
.step-bar{display:flex;gap:5px}
.step-bar i{width:26px;height:5px;border-radius:3px;background:var(--bg-3)}
.step-bar i.on{background:var(--brand)}
.outcome{display:grid;grid-template-columns:auto 1fr;gap:14px;align-items:baseline;background:var(--brand-tint);border:1px solid rgba(229,178,74,.35);border-radius:12px;padding:12px 16px;margin:4px 0 22px}
.outcome span{font-family:var(--font-mono);font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:var(--brand)}
.outcome p{margin:0;color:var(--text-primary);font-size:var(--text-base);max-width:none}
/* ---------- índice ---------- */
.print-index h2{margin-bottom:10px}
.idx-group{margin:16px 0 0;break-inside:avoid-page}
.print-index .idx-k{font-family:var(--font-mono);font-size:10.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--brand);margin:0 0 2px;padding-bottom:6px;border-bottom:1px solid var(--border-strong);max-width:none}
.print-index .idx-group ol{margin:0;display:grid}
.print-index .idx-group li{display:grid;grid-template-columns:52px 1fr auto;gap:12px;align-items:baseline;padding:7px 0;border-bottom:1px solid var(--border);break-inside:avoid}
.print-index .idx-group .idx-n{font-family:var(--font-display);font-weight:700;font-size:1.2rem;color:var(--text-secondary);line-height:1;padding:0;letter-spacing:0}
.print-index .idx-steps .idx-n{font-style:italic;color:var(--brand);font-size:1.6rem}
.print-index .idx-group li b{font-family:var(--font-display);font-size:1.08rem}
.print-index .idx-group li small{margin-top:2px}
.print-index .idx-group .idx-p{padding:0;font-family:var(--font-mono);font-size:var(--text-sm);color:var(--text-secondary);min-width:2.2em;text-align:right;font-variant-numeric:tabular-nums}
.pgmark{position:absolute;font-size:2px;line-height:1;color:#0E1620;white-space:nowrap}
section.ch{position:relative}
@media print{ .notes{grid-template-columns:1fr 1fr;column-gap:18px} }
@page{background:#0E1620}
/* Chrome solo pinta el fondo de @page (márgenes incluidos) si el esquema es claro */
@media print{:root{color-scheme:light}}

.src-list{display:grid;gap:18px;margin-top:20px}
.src-group{break-inside:auto}
.src-k{display:flex;gap:10px;align-items:baseline;font-family:var(--font-display);font-weight:600;font-size:1rem;color:var(--text-primary);margin:0 0 6px;padding-bottom:6px;border-bottom:1px solid var(--border-strong);max-width:none;break-after:avoid}
.src-k span{font-family:var(--font-mono);font-size:11px;color:var(--brand);min-width:16px}
.src-group ol{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;column-gap:22px}
.src-group li{display:grid;grid-template-columns:20px 1fr;gap:6px;padding:5px 0;border-bottom:1px solid var(--border);break-inside:avoid;margin:0}
.src-group li span{font-family:var(--font-mono);font-size:9.5px;color:var(--brand);padding-top:1px}
.src-group li b{display:block;font-size:10.5px;font-weight:600;color:var(--text-secondary);line-height:1.3}
.src-group li code{display:block;font-family:var(--font-mono);font-size:8.5px;color:var(--text-muted);word-break:break-all;line-height:1.35;margin-top:1px}


/* ---------- índice amplio (guía única) ---------- */
.toc2{break-after:page}
.toc2 h2{margin:0 0 6px}
.toc2__lead{margin:0 0 8px;color:var(--text-secondary);font-size:var(--text-sm);max-width:none}
.toc2__part{margin-top:30px;break-inside:auto}
.toc2__k{break-after:avoid;display:flex;align-items:baseline;gap:12px;margin:0 0 4px;padding-bottom:10px;border-bottom:1px solid var(--border-strong);max-width:none}
.toc2__k span{font-family:var(--font-mono);font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--brand)}
.toc2__k b{font-family:var(--font-display);font-weight:600;font-size:1.15rem;color:var(--text-primary)}
.toc2 ol{list-style:none;margin:0;padding:0;max-width:none}
.toc2 li{display:grid;grid-template-columns:44px 1fr 48px;column-gap:16px;align-items:baseline;padding:12px 0 13px;border-bottom:1px solid var(--border);margin:0;max-width:none;break-inside:avoid}
.toc2 .n{font-family:var(--font-mono);font-size:12.5px;color:var(--brand);letter-spacing:.04em}
.toc2 .t b{display:block;font-family:var(--font-display);font-weight:600;font-size:1.02rem;line-height:1.3;color:var(--text-primary)}
.toc2 .t small{display:block;margin-top:4px;font-size:var(--text-sm);line-height:1.45;color:var(--text-muted)}
.toc2 .idx-p{font-family:var(--font-mono);font-size:12.5px;color:var(--text-secondary);text-align:right;font-variant-numeric:tabular-nums}
/* ---------- portadilla de parte ---------- */
section.part{break-before:page;min-height:240mm;display:grid;align-content:center;gap:18px;padding:0}
.part__n{font-family:var(--font-display);font-weight:700;font-size:7rem;line-height:.85;color:var(--brand);letter-spacing:-.02em}
.part__k{font-family:var(--font-mono);font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--text-muted);margin:0}
.part h2{font-size:2.6rem;line-height:1.05;margin:0}
.part__lead{font-size:1.1rem;color:var(--text-secondary);max-width:34em;margin:0}
.part__list{list-style:none;margin:18px 0 0;padding:0;border-top:1px solid var(--border-strong);max-width:38em}
.part__list li{display:grid;grid-template-columns:44px 1fr;gap:14px;padding:10px 0;border-bottom:1px solid var(--border);margin:0;font-size:var(--text-base);color:var(--text-secondary)}
.part__list li span{font-family:var(--font-mono);font-size:12px;color:var(--brand)}
/* ---------- guía de lectura y repasos ---------- */
.print-guide{break-after:page}
.print-guide h2{margin-bottom:10px}
.print-guide h3{margin:26px 0 12px}
.guide-parts{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:18px}
.guide-parts > div{border:1px solid var(--border);border-radius:12px;background:var(--bg-1);padding:14px 16px;display:grid;gap:4px;align-content:start}
.guide-parts .k{font-family:var(--font-mono);font-size:11px;letter-spacing:.08em;color:var(--brand)}
.guide-parts b{font-family:var(--font-display);font-size:1.05rem;color:var(--text-primary)}
.guide-parts p{margin:0;font-size:var(--text-sm);color:var(--text-secondary);max-width:none}
.tbl tr.grp td{font-family:var(--font-mono);font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--brand);background:var(--bg-1);padding-top:14px}
.quiz{margin:34px 0 0;padding:20px 22px;border-radius:14px;border:1px dashed var(--border-strong);background:transparent;break-inside:avoid}
.quiz__k{margin:0;font-family:var(--font-mono);font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--brand);max-width:none}
.quiz__sub{margin:4px 0 12px;font-size:var(--text-sm);color:var(--text-muted);max-width:none}
.quiz ol{margin:0;padding-left:20px;display:grid;gap:8px}
.quiz li{max-width:none;font-size:var(--text-base);color:var(--text-primary)}
.quiz li::marker{color:var(--brand);font-family:var(--font-mono);font-size:12px}
.quiz li em{display:inline-block;margin-left:10px;font-family:var(--font-mono);font-size:10.5px;color:var(--text-muted)}
.guide-parts--6{grid-template-columns:repeat(3,1fr)}
#como-leer .guide-legend .gl-item{padding:8px 0}
#como-leer h3{margin:18px 0 8px}
#como-leer .guide-parts{margin-top:12px}
.guide-legend{display:grid;grid-template-columns:1fr 1fr;gap:10px 18px}
.gl-item{display:grid;grid-template-rows:auto 1fr;gap:6px;padding:12px 0;border-top:1px solid var(--border)}
.gl-item > p{margin:0;font-size:var(--text-sm);color:var(--text-secondary);max-width:none}
.gl-item .outcome,.gl-item .recap,.gl-item .example{margin:0;padding:8px 12px}
.gl-item .outcome{grid-template-columns:1fr;gap:4px}
.gl-item .outcome p{font-size:var(--text-sm)}
.gl-item .recap ul{margin:4px 0 0}
.gl-item .example{gap:4px}
.gl-tags{display:flex;gap:8px}
.gl-tags span{font-family:var(--font-mono);font-size:10px;letter-spacing:.08em;text-transform:uppercase;padding:3px 9px;border-radius:999px}
.gl-pub{color:var(--route-pub-ink);border:1px solid var(--route-pub);background:var(--route-pub-tint)}
.gl-priv{color:var(--route-priv-ink);border:1px solid var(--route-priv);background:var(--route-priv-tint)}
.gl-sample{margin:0;font-size:var(--text-base);color:var(--text-primary)}
.gl-own{font-family:var(--font-mono);font-size:10.5px!important;letter-spacing:.1em;text-transform:uppercase;color:var(--text-muted)!important}
.guide-foot{margin-top:22px;font-size:var(--text-xs);color:var(--text-muted);max-width:none}
.recap{margin:30px 0 4px;padding:16px 20px 16px 22px;border-radius:14px;background:var(--bg-1);border:1px solid var(--border);border-left:3px solid var(--brand);break-inside:avoid}
.recap__k{margin:0 0 8px;font-family:var(--font-mono);font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--brand);max-width:none}
.recap ul{margin:0;padding-left:18px;display:grid;gap:6px}
.recap li{font-size:var(--text-base);color:var(--text-primary);line-height:1.45;max-width:none}
.recap li::marker{color:var(--brand)}
/* índice en dos columnas: entra en una página */
.idx-cols{display:grid;grid-template-columns:1fr 1fr;column-gap:30px;align-items:start}
.idx-cols .idx-group:first-child{margin-top:12px}
.print-index .idx-group{margin-top:12px}
.print-index .idx-group li{padding:5px 0}
.notes li code{font-family:var(--font-mono);font-size:9px;color:var(--text-secondary);word-break:break-all}
'''
def _label(t,u):
    t=html.unescape(re.sub(r'<[^>]+>','',t)).strip()
    dom=re.sub(r'^https?://(www\.)?','',u).split('/')[0]
    if not t or t=='Fuente' or len(t)>70: t=dom
    return t,dom
def _short(u,n=78):
    u=re.sub(r'^https?://(www\.)?','',u)
    return u if len(u)<=n else u[:n-1]+'…'
FUENTES=[]
FUENTES_LETRA='K'
def notes_for(sec,mode='chapter'):
    urls=[];labels={}
    def repl(m):
        u,t=m.group(1),m.group(2)
        if u not in urls: urls.append(u); labels[u]=_label(t,u)
        n=urls.index(u)+1
        label=re.sub(r'<[^>]+>','',t).strip()
        if label in ('Fuente',): return f'<sup class="fn">{n}</sup>'
        return f'{t}<sup class="fn">{n}</sup>'
    sec=re.sub(r'<a href="(https?://[^"]+)">(.*?)</a>',repl,sec,flags=re.S)
    sec=sec.replace(' <sup class="fn">','<sup class="fn">')
    if not urls: return sec
    if mode=='end':
        num=re.search(r'<span class="step-num">([^<]+)</span>',sec)
        h2=re.search(r'<h2>(.*?)</h2>',sec,re.S)
        title=html.unescape(re.sub(r'<[^>]+>','',h2.group(1))).strip() if h2 else ''
        sid=re.search(r'id="([^"]+)"',sec).group(1)
        FUENTES.append(((num.group(1) if num else ''),title,sid,[(u,)+labels[u] for u in urls]))
        return sec
    items=''.join(f'<li><span>{i+1}</span><code>{html.escape(u)}</code></li>' for i,u in enumerate(urls))
    return sec[:sec.rindex('</section>')]+f'  <div class="notes-wrap"><p class="notes__k">Notas y fuentes</p><ol class="notes">{items}</ol></div>\n    </section>'
def fuentes_html():
    out=['    <section class="ch" id="fuentes">\n      <header class="step-open step-open--alt step-open--annex"><span class="step-num">'+FUENTES_LETRA+'</span><div class="step-meta"><p class="ch__label">Anexo</p></div></header>\n      <h2>Fuentes, <em>capítulo por capítulo</em></h2>\n      <p class="lead">Cada número chico en el texto remite a esta lista. Todas las páginas se abrieron y se leyeron; el registro de cada verificación está en el repositorio del proyecto.</p>\n      <div class="src-list">']
    for num,title,sid,items in FUENTES:
        lis=''.join(f'<li><span>{i+1}</span><div><b>{html.escape(lab[:1].upper()+lab[1:])}</b><code>{html.escape(_short(u))}</code></div></li>' for i,(u,lab,dom) in enumerate(items))
        out.append(f'<div class="src-group"><p class="src-k"><span>{html.escape(num)}</span>{html.escape(title)}</p><ol>{lis}</ol></div>')
    out.append('      </div>\n    </section>\n')
    return '\n'.join(out)
def build(body_path,title,footer,out,mode='chapter',letra='K',theme='dark'):
    global FUENTES_LETRA
    FUENTES.clear(); FUENTES_LETRA=letra
    b=R(body_path)
    b=b.replace('{{CORTE}}',CORTE)
    b=re.sub(r'<section class="ch".*?</section>',lambda m:notes_for(m.group(0),mode),b,flags=re.S)
    if mode=='end' and FUENTES:
        i=b.rindex('</main>'); b=b[:i]+fuentes_html()+b[i:]
    b=re.sub(r'(<section class="ch" id="([^"]+)">)',lambda m:m.group(1)+f'<span class="pgmark" aria-hidden="true">@@{m.group(2)}@@</span>',b)
    pj=os.path.join(SRC,'pages.json')
    pages=json.load(open(pj)).get(os.path.basename(out),{}) if os.path.exists(pj) else {}
    b=re.sub(r'<span class="idx-p" data-for="([^"]+)"></span>',lambda m:f'<span class="idx-p" data-for="{m.group(1)}">{pages.get(m.group(1),"")}</span>',b)
    # cualquier enlace restante fuera de secciones: texto plano
    b=re.sub(r'<a href="[^"]*">(.*?)</a>',r'\1',b,flags=re.S)
    c=css.replace('content:"realto · Cómo tokenizar un inmueble en Argentina"',f'content:"{footer}"')
    j=js
    extra_css=''
    if theme=='paper':
        # figuras numeradas por capítulo (Figura 7.2), como en los informes del FSB o Citi
        def numfig(m):
            sec=m.group(0); num=re.search(r'<span class="step-num[^"]*">([^<]+)</span>',sec)
            if not num: return sec
            c=num.group(1).strip(); c=str(int(c)) if c.isdigit() else c
            k=[0]
            def r(mm):
                k[0]+=1; return mm.group(1)+f'<span class="fig__n">Figura {c}.{k[0]}</span>'
            return re.sub(r'(<p class="fig__title">)',r,sec)
        b=re.sub(r'<section class="ch".*?</section>',numfig,b,flags=re.S)
        # secciones a apretar para no dejar páginas casi vacías (lo calcula viudas.py)
        tj=os.path.join(SRC,'tight.json')
        tight=json.load(open(tj)) if os.path.exists(tj) else {}
        b=re.sub(r'<section class="ch" id="([^"]+)">',lambda m:f'<section class="ch{" tight" if tight.get(m.group(1),0)>=1 else ""}{" tight2" if tight.get(m.group(1),0)>=2 else ""}{" tight3" if tight.get(m.group(1),0)>=3 else ""}" id="{m.group(1)}">',b)
        # edición en papel: fondo blanco; los grises de los gráficos pasan a tinta
        extra_css=paper
        for a,b2 in (('rgba(236,228,208,.08)','rgba(20,33,58,.08)'),('rgba(236,228,208,.18)','rgba(20,33,58,.25)'),
                     ('rgba(164,180,202,.45)','rgba(106,114,128,.35)'),('rgba(164,180,202,.55)','rgba(106,114,128,.45)'),
                     ('rgba(229,178,74,.14)','rgba(198,138,30,.16)'),('rgba(229,178,74,.18)','rgba(198,138,30,.2)')):
            j=j.replace(a,b2)
    head='<!doctype html>\n<html lang="es">\n' if theme=='paper' else ''
    page=head+f'<meta charset="utf-8">\n<title>{title}</title>\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500&family=Source+Sans+3:wght@300;400;600;700&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&display=swap">\n<style>\n{fonts}\n{c}\n{EXTRA}\n{diagrams}\n{extra_css}\n</style>\n{b}\n<script>{j}</script>\n'
    open(out,'w',encoding='utf-8').write(page)
    print(out, len(page), page.count('<a '))
DOCS=[
    ('guia.body.html','Tokenización, de punta a punta','realto · Guía de tokenización','guia-tokenizacion-realto.html','end','G','paper'),
    ('informe.body.html','Tokenización: el mundo y Argentina','realto · Informe: tokenización en el mundo y en Argentina','informe-tokenizacion-realto.html'),
    ('roadmap.body.html','Road map de tokenización','realto · Road map: cómo tokenizar un activo en Argentina','roadmap-tokenizacion-inmuebles.html','end'),
    ('estrategia.body.html','Estrategia de venta','realto · Estrategia de venta de inmuebles tokenizados','estrategia-venta-inmuebles-tokenizados.html'),
]
if __name__=='__main__':
    for body,title,footer,out,*m in DOCS:
        if os.path.exists(os.path.join(SRC,body)): build(body,title,footer,os.path.join(OUT,out),*m)
