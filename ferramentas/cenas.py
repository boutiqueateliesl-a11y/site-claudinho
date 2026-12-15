"""Cenas animadas do topo do site: o Claudinho em ação, em traço de linha (estilo caderno de esboço)."""

K = "#2B2A33"      # tinta
P = "#FBF6EE"      # papel
OR = "#D97757"     # laranja

def braco(pts, w=26):
    """Manga laranja com contorno de tinta + mão em linha. pts = caminho do ombro até a mão."""
    (x0, y0), (x1, y1), (x2, y2) = pts
    d = f"M{x0} {y0}Q{x1} {y1} {x2} {y2}"
    hx, hy = pts[-1]
    return (f'<path d="{d}" stroke="{K}" stroke-width="{w+5}" stroke-linecap="round" fill="none"/>'
            f'<path d="{d}" stroke="{OR}" stroke-width="{w}" stroke-linecap="round" fill="none"/>'
            f'<path d="M{hx-13} {hy+2}c-1-10 6-17 15-16 9 1 14 9 12 18-2 8-10 12-18 10-6-1-9-6-9-12z" fill="{P}" stroke="{K}" stroke-width="2.5"/>'
            f'<path d="M{hx-6} {hy-8}l2 9M{hx+1} {hy-10}l1 9" stroke="{K}" stroke-width="2" stroke-linecap="round"/>')

LN = f'fill="none" stroke="{K}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"'

def svg(i, titulo, corpo):
    return (f'<svg class="tela t{i}" viewBox="0 0 400 300" role="img" aria-label="{titulo}">{corpo}</svg>')

MONTAGEM = svg(1, "Claudinho montando um guarda-roupa", f'''
<path d="M70 150c0-62 50-112 112-112s112 50 112 112-50 108-112 108S70 212 70 150z" fill="#FBEBB5"/>
<g {LN}>
 <path d="M40 262h320"/>
 <rect x="110" y="42" width="128" height="218" rx="3" fill="{P}"/>
 <path d="M174 42v218M118 110h48M118 172h48M182 120h48"/>
 <path d="M238 46l42 16v190l-42 8" fill="{P}"/><circle cx="271" cy="158" r="3"/>
 <path d="M60 256l34-10 26 8-34 10z"/><path d="M70 254l20-6"/>
 <path d="M300 258l8-4M318 260l4-6M286 262l7 1"/>
</g>
<g class="vibra">
 <g {LN}>
  <path d="M296 76h48a10 10 0 0 1 10 10v6a10 10 0 0 1-10 10h-48z" fill="{OR}"/>
  <path d="M284 80h12v18h-12z" fill="#FBEBB5"/>
  <path d="M284 89h-34" stroke-width="3.5"/>
  <path d="M312 102l-5 44h24l3-44" fill="{P}"/>
  <path d="M302 146h36v14h-36z" fill="{K}"/>
 </g>
 <g class="faisca" stroke="{OR}" stroke-width="2.5" stroke-linecap="round"><path d="M246 78l-7-6M244 100l-7 6M242 89h-9"/></g>
 {braco([(400, 176), (366, 168), (322, 126)])}
</g>''')

CHUVEIRO = svg(2, "Claudinho trocando um chuveiro", f'''
<path d="M104 140c0-64 52-114 116-114s114 52 114 114-50 116-114 116-116-52-116-116z" fill="#CFE3F2"/>
<g stroke="{K}" stroke-width="1.5" opacity=".18"><path d="M90 30v250M142 30v250M194 30v250M246 30v250M298 30v250M350 30v250M60 60h320M60 112h320M60 164h320M60 216h320M60 268h320"/></g>
<g {LN}>
 <path d="M246 0v74" stroke-width="7"/><path d="M246 0v74" stroke="#E7ECF2" stroke-width="2.5"/>
 <path d="M200 98c0-14 20-22 46-22s46 8 46 22z" fill="#E7ECF2"/><path d="M200 98h92"/>
 <path d="M306 66a28 28 0 0 1 8 34" stroke="{OR}"/><path d="M308 96l6 5 4-8" stroke="{OR}"/>
</g>
<g class="agua" stroke="#5E9BD1" stroke-width="3" stroke-linecap="round"><path class="a1" d="M212 110v12"/><path class="a2" d="M228 112v12"/><path class="a3" d="M246 110v12"/><path class="a4" d="M264 112v12"/><path class="a5" d="M280 110v12"/></g>
<g class="gira">{braco([(70, 300), (100, 190), (196, 108)])}</g>''')

TV = svg(3, "Claudinho instalando um suporte de TV", f'''
<path d="M84 150c0-62 52-112 116-112s116 50 116 112-52 110-116 110S84 212 84 150z" fill="#D6EDDF"/>
<g class="tv">
 <g {LN}>
  <rect x="88" y="84" width="224" height="132" rx="6" fill="{K}"/>
  <rect x="96" y="92" width="208" height="116" rx="3" fill="{P}"/>
  <path d="M118 112l40 60M150 110l26 38" stroke="#CFE3F2" stroke-width="6"/>
  <rect x="150" y="62" width="100" height="16" rx="4" fill="#FBEBB5"/>
  <rect x="186" y="65" width="28" height="10" rx="5" fill="#fff"/>
  <path d="M196 65v10M204 65v10" stroke-width="1.5"/>
 </g>
 <circle class="bolha" cx="200" cy="70" r="3.5" fill="{OR}"/>
</g>
<g {LN}><path d="M176 216v24M224 216v24"/><path d="M150 252l4 5M246 250l-3 6M200 258v6" stroke-width="2"/></g>
{braco([(400, 210), (360, 196), (318, 160)])}''')

TORNEIRA = svg(4, "Claudinho consertando uma torneira", f'''
<path d="M90 160c0-60 50-110 112-110s110 50 110 110-48 104-110 104S90 220 90 160z" fill="#FADCC8"/>
<g {LN}>
 <path d="M40 200h320"/>
 <path d="M104 200c10 56 60 76 98 76s88-20 98-76" fill="{P}"/>
 <path d="M206 184h28v16h-28z" fill="#E7ECF2"/>
 <path d="M220 184v-44c0-26-20-30-34-30h-28v14h26c8 0 12 4 12 14v46" fill="#E7ECF2"/>
 <path d="M220 150h30v9h-30z" fill="#E7ECF2"/>
 <path d="M158 110v14"/>
</g>
<path class="pinga" d="M158 132q-4 8 0 11q4-3 0-11z" fill="#5E9BD1"/>
<g class="chave">
 <path d="M244 194l78 34" stroke="{K}" stroke-width="15" stroke-linecap="round"/>
 <path d="M244 194l78 34" stroke="#9aa8ba" stroke-width="10" stroke-linecap="round"/>
 <path d="M226 184a14 14 0 1 0 24 14l-8-4a6 6 0 1 1-8-6z" fill="#9aa8ba" stroke="{K}" stroke-width="2.5" stroke-linejoin="round"/>
 {braco([(400, 290), (360, 262), (318, 230)])}
</g>''')

CENAS = [MONTAGEM, CHUVEIRO, TV, TORNEIRA]
LEGENDAS = ["montando um guarda-roupa", "trocando um chuveiro", "instalando o suporte da TV", "consertando a torneira"]

def player():
    leg = "".join(f'<li class="l{i}">{t}</li>' for i, t in enumerate(LEGENDAS, 1))
    pontos = "".join(f'<i class="p{i}"></i>' for i in range(1, 5))
    return (f'<figure class="player"><div class="telas">{"".join(CENAS)}</div>'
            f'<figcaption><span class="agora">Agora o Claudinho está</span><ol class="legendas">{leg}</ol>'
            f'<span class="pontos" aria-hidden="true">{pontos}</span></figcaption></figure>')
