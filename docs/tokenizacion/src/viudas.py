"""Detecta secciones del informe cuya última página queda casi vacía y las marca
en tight.json para que build.py las apriete (nivel 1 y después 2).
Uso: python3 viudas.py  (con el PDF recién exportado y pages.json al día)."""
import json,os,pypdf
SRC=os.path.dirname(os.path.abspath(__file__))
pdf=os.path.join(os.path.dirname(SRC),'informe-tokenizacion-realto.pdf')
pages=json.load(open(os.path.join(SRC,'pages.json')))['informe-tokenizacion-realto.html']
tj=os.path.join(SRC,'tight.json'); tight=json.load(open(tj)) if os.path.exists(tj) else {}
r=pypdf.PdfReader(pdf); starts=sorted((v,k) for k,v in pages.items())
HDR='realto · Tokenización, de punta a punta Informe de formación · Diciembre 2026'
changed=[]
for i,p in enumerate(r.pages):
    n=i+1; t=(p.extract_text() or '').replace(HDR,'').strip()
    if n in [v for v,_ in starts] or 'PARTE ' in t[:40]: continue
    if len(t)<520:
        own=[k for v,k in starts if v<=n]
        if not own: continue
        sid=own[-1]
        if tight.get(sid,0)<3: tight[sid]=tight.get(sid,0)+1; changed.append((n,sid,len(t)))
json.dump(tight,open(tj,'w'),indent=1)
print('cambios',changed)
