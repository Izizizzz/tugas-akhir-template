# Audit lanjutan: posisi caption, header/footer, numbering bab, front matter
import sys, re
from docx import Document
from docx.oxml.ns import qn

path = sys.argv[1]
doc = Document(path)
body = doc.element.body

# map: index paragraf -> punya gambar?
paras = doc.paragraphs
def has_image(p):
    return bool(p._element.findall('.//' + qn('a:blip')))

print("=== POSISI CAPTION GAMBAR (apakah caption di BAWAH gambar) ===")
bad_fig, ok_fig = [], 0
for i, p in enumerate(paras):
    t = p.text.strip()
    m = re.match(r'^Gambar\s*(\d+)', t)
    if not m:
        continue
    prev_img = any(has_image(paras[j]) for j in range(max(0, i-3), i))
    next_img = any(has_image(paras[j]) for j in range(i+1, min(len(paras), i+4)))
    if prev_img:
        ok_fig += 1
    else:
        bad_fig.append((i, m.group(1), 'gambar-di-BAWAH-caption' if next_img else 'tak-ketemu-gambar-sekitar', t[:60]))
print(f"caption gambar dengan gambar di atasnya (BENAR): {ok_fig}")
for b in bad_fig:
    print("  !", b)

print("\n=== POSISI CAPTION TABEL (apakah caption di ATAS tabel) ===")
# urutan elemen body
seq = []
for child in body.iterchildren():
    if child.tag == qn('w:p'):
        seq.append(('p', child))
    elif child.tag == qn('w:tbl'):
        seq.append(('tbl', child))
bad_tbl, ok_tbl = [], 0
for k, (kind, el) in enumerate(seq):
    if kind != 'p':
        continue
    txt = ''.join(el.itertext()).strip()
    m = re.match(r'^Tabel\s*(\d+)', txt)
    if not m:
        continue
    nxt = [s[0] for s in seq[k+1:k+4]]
    if 'tbl' in nxt:
        ok_tbl += 1
    else:
        prv = [s[0] for s in seq[max(0,k-3):k]]
        bad_tbl.append((m.group(1), 'tabel-di-ATAS-caption' if 'tbl' in prv else 'tak-ketemu-tabel', txt[:60]))
print(f"caption tabel dengan tabel di bawahnya (BENAR): {ok_tbl}")
for b in bad_tbl:
    print("  !", b)

print("\n=== HEADER / FOOTER PER SECTION ===")
for i, s in enumerate(doc.sections):
    for label, hf in (('header', s.header), ('footer', s.footer),
                      ('even_header', s.even_page_header), ('first_header', s.first_page_header)):
        txt = ' | '.join(p.text.strip() for p in hf.paragraphs if p.text.strip())
        fld = 'PAGE-field' if hf._element.findall('.//' + qn('w:instrText')) or hf._element.findall('.//' + qn('w:fldSimple')) else ''
        align = [str(p.paragraph_format.alignment) for p in hf.paragraphs]
        if txt or fld:
            print(f"[sec {i}] {label}: linked={hf.is_linked_to_previous} text='{txt}' {fld} align={align}")
    # pgNumType
    sectPr = s._sectPr
    pg = sectPr.find(qn('w:pgNumType'))
    print(f"[sec {i}] pgNumType: {pg.attrib if pg is not None else None} | titlePg={sectPr.find(qn('w:titlePg')) is not None}")

print("\n=== NUMBERING BAB (Heading 1) ===")
for i, p in enumerate(paras):
    if p.style.name in ('Heading 1', 'judul (level 1)'):
        numpr = p._element.find(qn('w:pPr') + '/' + qn('w:numPr')) if False else p._element.pPr.numPr if p._element.pPr is not None else None
        print(f"[{i:5d}] {p.style.name:<16} numPr={'ada' if numpr is not None else 'TIDAK'} | {p.text.strip()[:50]}")

print("\n=== URUTAN FRONT MATTER (paragraf 0-80, non-kosong, dipangkas) ===")
for i, p in enumerate(paras[:80]):
    t = p.text.strip()
    if t and (t.isupper() or p.style.name.lower().startswith(('heading', 'judul', 'title'))):
        print(f"[{i:3d}] {p.style.name:<22} | {t[:70]}")
