"""Membuat gambar/alur.svg, gambar/alur-hp.svg, dan docs/index.html. Jalankan: python3 alat/alur.py"""
import json, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
PER = [('Harian', 'Cuci baju', '#e2b071'), ('Mingguan', 'Belajar statistik', '#b9c48e'),
       ('Bulanan', 'Bayar kos', '#d3a3b2'), ('Tahunan', 'Baca 12 buku', '#93bfc0')]

def tata(hp):
    if hp:
        L, T = 400, 560
        K = {'tulis': (200, 52, 210, 64), 'app': (200, 158, 160, 60), 'timer': (200, 402, 190, 60), 'selesai': (200, 506, 170, 60)}
        for i in range(4): K['p%d' % i] = (53 + i * 98, 280, 90, 50)
        def jalur(i):
            x = K['p%d' % i][0]
            return f'M200 52V221H{x}V339H200V506'
    else:
        L, T = 960, 364
        K = {'tulis': (100, 182, 160, 68), 'app': (296, 182, 128, 68), 'timer': (712, 182, 146, 68), 'selesai': (882, 182, 120, 68)}
        for i in range(4): K['p%d' % i] = (504, 50 + i * 88, 136, 52)
        def jalur(i):
            y = K['p%d' % i][1]
            return f'M100 182H398V{y}H606V182H882'
    return {'L': L, 'T': T, 'K': K, 'J': [jalur(i) for i in range(4)]}

JUDUL = {'tulis': ('Tulis tugas', ''), 'app': ('Arunika', 'pilih waktunya'), 'timer': ('Timer fokus', 'kalau perlu'), 'selesai': ('Selesai', 'dicentang')}
for i, p in enumerate(PER): JUDUL['p%d' % i] = (p[0], '')

def svg(hp):
    t = tata(hp); D = 16; jeda = D / 4; o = []
    o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {t["L"]} {t["T"]}" role="img" aria-label="Tugas ditulis, dibagi menjadi harian, mingguan, bulanan, atau tahunan, dikerjakan dengan timer, lalu selesai">')
    o.append('<style>text{font-family:"Segoe UI",system-ui,-apple-system,Roboto,sans-serif;text-anchor:middle;fill:#fbf4e6}.j{font-size:%dpx;font-weight:600}.k{font-size:13px;fill:#cfc8b0}.g{fill:none;stroke:#77745a;stroke-width:2}.b{fill:#3d3b28;stroke:#8d8a6c;stroke-width:1.5}@media(prefers-reduced-motion:reduce){.t{display:none}}</style>' % (15 if hp else 17))
    o.append(f'<rect width="{t["L"]}" height="{t["T"]}" rx="14" fill="#2b2a1e"/>')
    o += [f'<path class="g" d="{j}"/>' for j in t['J']]
    for i, p in enumerate(PER):
        o.append(f'<g class="t" fill="{p[2]}"><circle r="13" opacity=".22"/><circle r="6.5"/><animateMotion dur="{D}s" begin="{i*jeda-D+.01:g}s" repeatCount="indefinite" path="{t["J"][i]}" calcMode="linear" keyPoints="0;0;1;1" keyTimes="0;.03;.8;1"/></g>')
    for k, (x, y, w, h) in t['K'].items():
        j, s = JUDUL[k]; dua = s or k == 'tulis'
        g = f'<rect class="b" x="{x-w/2:g}" y="{y-h/2:g}" width="{w}" height="{h}" rx="9"'
        if k[0] == 'p': g += f' style="stroke:{PER[int(k[1])][2]}"'
        o.append(g + '/>')
        o.append(f'<text class="j" x="{x}" y="{y-4 if dua else y+5.5}">{j}</text>')
        if s: o.append(f'<text class="k" x="{x}" y="{y+17}">{s}</text>')
        if k == 'tulis':
            for i, p in enumerate(PER):
                o.append(f'<text class="k" x="{x}" y="{y+17}" style="fill:{p[2]}" opacity="{int(i==0)}">{p[1]}<animate attributeName="opacity" dur="{D}s" begin="{i*jeda-D+.01:g}s" repeatCount="indefinite" values="0;1;1;0;0" keyTimes="0;.02;.22;.25;1"/></text>')
    return '\n'.join(o) + '\n</svg>\n'

open('gambar/alur.svg', 'w').write(svg(False)); open('gambar/alur-hp.svg', 'w').write(svg(True))
h = open('alat/alur.html').read()
h = h.replace('/*DATA*/', 'const PER=%s,TATA=%s,JUDUL=%s;' % tuple(json.dumps(x, ensure_ascii=False) for x in (PER, [tata(False), tata(True)], JUDUL)))
open('docs/index.html', 'w').write(h)
