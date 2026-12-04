# Audit format DOCX terhadap PPKI v4 (read-only)
import sys, re, collections
from docx import Document
from docx.shared import Cm

path = sys.argv[1]
doc = Document(path)

def emu2cm(v):
    return round(v / 360000, 2) if v is not None else None

print("=== SECTIONS / PAGE SETUP ===")
for i, s in enumerate(doc.sections):
    print(f"[sec {i}] page={emu2cm(s.page_width)}x{emu2cm(s.page_height)} cm "
          f"L={emu2cm(s.left_margin)} R={emu2cm(s.right_margin)} T={emu2cm(s.top_margin)} B={emu2cm(s.bottom_margin)} "
          f"hdr={emu2cm(s.header_distance)} ftr={emu2cm(s.footer_distance)} "
          f"start={s.start_type} mirror={s.different_first_page_header_footer}")

print("\n=== STYLE 'Normal' ===")
n = doc.styles['Normal']
print("font:", n.font.name, n.font.size.pt if n.font.size else None)
pf = n.paragraph_format
print("spacing:", pf.line_spacing, "before:", pf.space_before, "after:", pf.space_after,
      "first_indent:", emu2cm(pf.first_line_indent) if pf.first_line_indent else None,
      "align:", pf.alignment)

print("\n=== HEADING STYLES ===")
for st in doc.styles:
    if st.name.lower().startswith(('heading', 'judul', 'caption', 'keterangan')):
        f = st.font
        p = getattr(st, 'paragraph_format', None)
        print(f"- {st.name}: font={f.name} size={f.size.pt if f.size else None} bold={f.bold} "
              f"caps={f.all_caps} spacing={p.line_spacing if p else None} align={p.alignment if p else None}")

print("\n=== PARAGRAPH STYLE USAGE (top 25) ===")
c = collections.Counter(p.style.name for p in doc.paragraphs)
for k, v in c.most_common(25):
    print(f"{v:5d}  {k}")

print("\n=== BAB / HEADING TEXTS ===")
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    if not t:
        continue
    if p.style.name.lower().startswith('heading') or re.match(r'^(BAB\s+)?[IVX]+\s+[A-Z]', t):
        if len(t) < 90:
            print(f"[{i:5d}] {p.style.name:<12} | {t}")

print("\n=== CAPTION PARAGRAPHS (Tabel/Gambar) ===")
caps = [(i, p.style.name, p.text.strip()[:80]) for i, p in enumerate(doc.paragraphs)
        if re.match(r'^(Tabel|Gambar|Lampiran)\s*\d', p.text.strip())]
print("total:", len(caps))
for i, s, t in caps[:12]:
    print(f"[{i:5d}] {s:<12} | {t}")
print("...")
for i, s, t in caps[-6:]:
    print(f"[{i:5d}] {s:<12} | {t}")

print("\n=== SAMPEL PARAGRAF BODY (indent & spacing) ===")
cnt = 0
for i, p in enumerate(doc.paragraphs):
    if p.style.name in ('Normal', 'Body Text') and len(p.text.strip()) > 200:
        pf = p.paragraph_format
        print(f"[{i:5d}] indent={emu2cm(pf.first_line_indent) if pf.first_line_indent else 'inherit'} "
              f"ls={pf.line_spacing} before={pf.space_before} after={pf.space_after} align={pf.alignment} "
              f"| {p.text.strip()[:60]}")
        cnt += 1
        if cnt >= 8:
            break

print("\n=== WORD COUNT (kasar) ===")
words = sum(len(p.text.split()) for p in doc.paragraphs)
print("paragraf:", len(doc.paragraphs), "kata (body, tanpa tabel):", words)
print("tabel:", len(doc.tables))
