# Profil gaya prosa naskah (read-only) — bantu cek pola kalimat pada naskah DOCX
# Pakai: PYTHONIOENCODING=utf-8 python profil_gaya.py "<path .docx>"
import sys, re, statistics, collections
from docx import Document

if len(sys.argv) < 2:
    print("Usage: python profil_gaya.py <path-to-docx>")
    sys.exit(1)

doc = Document(sys.argv[1])
paras = [p.text.strip() for p in doc.paragraphs
         if (p.style.name.startswith('Paragraf') or p.style.name in ('Normal', 'Body Text'))
         and len(p.text.split()) > 25]

if not paras:
    print("Tidak ada paragraf prosa >25 kata yang cocok ditemukan.")
    sys.exit(0)

sents = [s.strip() for p in paras for s in re.split(r'(?<=[.!?])\s+', p) if len(s.split()) > 3]
wl = [len(s.split()) for s in sents]

print(f"paragraf prosa: {len(paras)} | kalimat: {len(sents)}")
if len(wl) >= 2:
    print(f"kata/kalimat: median {statistics.median(wl)} stdev {statistics.stdev(wl):.1f} | "
          f"<=10: {sum(w<=10 for w in wl)}  11-20: {sum(11<=w<=20 for w in wl)}  "
          f"21-30: {sum(21<=w<=30 for w in wl)}  >30: {sum(w>30 for w in wl)}")
print(f"kata/paragraf: median {statistics.median([len(p.split()) for p in paras])}")
print()

print("=== pola yang dipantau (alat diagnosis kandidat, bukan kuota) ===")
patterns = ['sehingga', 'yang', 'tersebut', 'merupakan|adalah', 'digunakan', 'dilakukan']
for pola in patterns:
    n = sum(len(re.findall(r'\b(?:' + pola + r')\b', p, re.I)) for p in paras)
    print(f"  {pola:20s} {n:5d}")

n_yang3 = sum(len(re.findall(r'\byang\b', s)) >= 3 for s in sents)
n_long = sum(w > 35 for w in wl)
print(f"  {'kalimat >=3 yang':20s} {n_yang3:5d}")
print(f"  {'kalimat >35 kata':20s} {n_long:5d}")
print()

print("=== pembuka paragraf terbanyak ===")
for k, v in collections.Counter(p.split()[0] for p in paras).most_common(10):
    print(f"  {v:4d}  {k}")
print()

print("=== contoh kalimat kandidat ===")
for label, pred in (("sehingga", lambda s: ' sehingga ' in s),
                    (">=3 yang", lambda s: len(re.findall(r'\byang\b', s)) >= 3),
                    (">35 kata", lambda s: len(s.split()) > 35)):
    hits = [s for s in sents if pred(s)]
    print(f"-- {label} ({len(hits)}):")
    for s in hits[:3]:
        print(f"   {s[:170]}")
