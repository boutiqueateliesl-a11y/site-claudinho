"""Antes e depois do Claudinho, em traço de lápis. Cada atividade tem uma cena 'antes' e uma 'depois'."""
import math
from lapis import Desenho

MANTEIGA, CEU, MENTA, PESSEGO = "#F2D372", "#8FBCE0", "#9ED1B2", "#F2A98A"
LARANJA, MADEIRA, METAL, AGUA, BRANCO = "#D97757", "#E0B57E", "#B9C4D2", "#5E9BD1", "#FFFFFF"

def chao(d, y=262):
    d.linha([(30, y), (370, y)])

def brilho(d, x, y, s=1.0):
    d.linha([(x, y - 12 * s), (x, y + 12 * s)], cor=LARANJA); d.linha([(x - 12 * s, y), (x + 12 * s, y)], cor=LARANJA)
    d.linha([(x - 6 * s, y - 6 * s), (x + 6 * s, y + 6 * s)], cor=LARANJA, peso=.7); d.linha([(x - 6 * s, y + 6 * s), (x + 6 * s, y - 6 * s)], cor=LARANJA, peso=.7)

def gota(d, x, y, cor=AGUA):
    d.forma([(x, y - 9), (x + 5, y), (x + 3, y + 5), (x - 3, y + 5), (x - 5, y)], cor)

# ---------- 1. montagem de móveis ----------
def montagem_antes():
    d = Desenho(11); d.mancha(200, 150, 112, MANTEIGA); chao(d)
    d.forma(d.ret(86, 172, 150, 90), MADEIRA)
    d.linha([(86, 200), (236, 200)]); d.forma(d.ret(104, 216, 40, 26), BRANCO)
    d.linha([(206, 246), (206, 222)]); d.linha([(199, 229), (206, 222), (213, 229)])
    d.forma([(106, 172), (226, 168), (224, 122), (108, 127)], MADEIRA); d.linha([(107, 149), (225, 145)])
    d.forma([(262, 262), (278, 262), (334, 88), (318, 84)], MADEIRA)
    d.forma([(38, 258), (78, 247), (104, 256), (62, 268)], BRANCO)
    for x, y in [(298, 256), (316, 250), (330, 258), (288, 248)]:
        d.linha([(x, y), (x + 6, y - 4)], peso=1.3)
    return d

def montagem_depois():
    d = Desenho(12); d.mancha(200, 150, 112, MANTEIGA); chao(d)
    d.forma(d.ret(112, 40, 176, 12), MADEIRA)
    d.forma(d.ret(120, 52, 160, 206), BRANCO)
    d.linha([(200, 52), (200, 258)])
    d.linha([(192, 146), (192, 168)], peso=1.4); d.linha([(208, 146), (208, 168)], peso=1.4)
    d.forma(d.ret(128, 258, 12, 6), MADEIRA); d.forma(d.ret(260, 258, 12, 6), MADEIRA)
    brilho(d, 316, 70); brilho(d, 92, 108, .7)
    return d

# ---------- 2. chuveiro ----------
def azulejos(d):
    for x in range(88, 360, 52):
        d.partes.append(f'<path d="M{x} 30V280" stroke="#2B2A33" stroke-width="1" opacity=".14"/>')
    for y in range(58, 290, 52):
        d.partes.append(f'<path d="M50 {y}H370" stroke="#2B2A33" stroke-width="1" opacity=".14"/>')

def ducha(d):
    d.forma(d.ret(240, 0, 10, 76), METAL)
    arco = [(245 - 47 * math.cos(k / 12 * math.pi), 100 - 24 * math.sin(k / 12 * math.pi)) for k in range(13)]
    d.forma(arco, METAL)

def chuveiro_antes():
    d = Desenho(21); d.mancha(222, 146, 116, CEU); azulejos(d); ducha(d)
    gota(d, 232, 128); gota(d, 258, 150)
    d.linha([(150, 210), (168, 228)], peso=1.2); d.linha([(168, 210), (150, 228)], peso=1.2)
    return d

def chuveiro_depois():
    d = Desenho(22); d.mancha(222, 146, 116, CEU); azulejos(d); ducha(d)
    for i, x in enumerate(range(210, 286, 12)):
        d.linha([(x, 112 + i % 2 * 6), (x - 10 + i * 3, 236)], cor=AGUA, peso=.9)
    for x in (150, 320):
        d.linha([(x, 140), (x - 8, 124), (x + 4, 110), (x - 4, 94)], cor="#9aa8ba", peso=.9)
    brilho(d, 120, 70, .8)
    return d

# ---------- 3. suporte de TV ----------
def tv_antes():
    d = Desenho(31); d.mancha(200, 150, 112, MENTA); chao(d)
    d.forma([(212, 262), (338, 262), (352, 170), (230, 162)], "#3a3945")
    d.forma([(222, 254), (332, 254), (344, 178), (236, 171)], BRANCO)
    d.forma(d.ret(86, 228, 74, 34), MADEIRA); d.linha([(86, 240), (160, 240)])
    for x, y in [(160, 96), (240, 96)]:
        d.linha([(x - 6, y - 6), (x + 6, y + 6)], peso=1.1); d.linha([(x - 6, y + 6), (x + 6, y - 6)], peso=1.1)
    return d

def tv_depois():
    d = Desenho(32); d.mancha(200, 150, 112, MENTA); chao(d)
    d.forma(d.ret(86, 82, 228, 134), "#3a3945")
    d.forma(d.ret(95, 91, 210, 116), BRANCO)
    d.linha([(118, 110), (152, 160)], cor=CEU, peso=1.6); d.linha([(146, 108), (170, 142)], cor=CEU, peso=1.6)
    d.forma(d.ret(150, 60, 100, 16), MANTEIGA); d.forma(d.ret(186, 63, 28, 10), BRANCO)
    d.forma(d.circ_pts(200, 68, 3.5, 10), LARANJA, linha=False)
    brilho(d, 336, 70, .8)
    return d

# ---------- 4. torneira ----------
def pia(d):
    d.linha([(40, 200), (360, 200)])
    d.forma([(104, 200), (300, 200), (284, 240), (250, 266), (202, 274), (154, 266), (120, 240)], BRANCO)
    d.forma(d.ret(206, 184, 28, 16), METAL)
    d.forma([(212, 184), (228, 184), (228, 136), (220, 112), (196, 106), (156, 106), (156, 122), (192, 122), (208, 128), (212, 140)], METAL)
    d.forma(d.ret(228, 146, 32, 10), METAL)

def torneira_antes():
    d = Desenho(41); d.mancha(204, 160, 110, PESSEGO); pia(d)
    for y in (140, 168, 196):
        gota(d, 160, y)
    d.forma(d.circ_pts(176, 232, 26, 20, .12), AGUA, linha=False)
    return d

def torneira_depois():
    d = Desenho(42); d.mancha(204, 160, 110, PESSEGO); pia(d)
    d.forma([(282, 196), (352, 172), (356, 182), (290, 204)], METAL, peso=.9)
    brilho(d, 136, 140, .8); brilho(d, 312, 120, .6)
    return d

# ---------- final ----------
def final():
    d = Desenho(51)
    for cx, cy, r, c in [(130, 120, 70, MANTEIGA), (270, 110, 64, CEU), (120, 220, 58, MENTA), (290, 220, 66, PESSEGO)]:
        d.mancha(cx, cy, r, c)
    chao(d, 266)
    d.forma([(232, 168), (248, 60), (262, 62), (248, 170)], MADEIRA)
    d.forma(d.ret(238, 46, 34, 18), METAL)
    d.forma([(150, 170), (128, 86), (140, 82), (164, 168)], LARANJA)
    d.forma([(124, 88), (116, 66), (128, 62), (136, 84)], METAL)
    d.forma([(186, 170), (196, 74), (208, 75), (200, 170)], METAL)
    d.forma(d.circ_pts(202, 70, 12, 14, .05), METAL)
    d.forma(d.ret(100, 166, 200, 22), LARANJA)
    d.forma(d.ret(108, 188, 184, 76), LARANJA)
    d.linha([(170, 166), (174, 146), (226, 146), (230, 166)], peso=1.4)
    d.forma(d.ret(186, 206, 28, 14), BRANCO)
    return d

ATIVIDADES = [
    ("Montagem de móveis", montagem_antes, montagem_depois, "caixas do móvel no chão", "guarda-roupa montado"),
    ("Troca de chuveiro", chuveiro_antes, chuveiro_depois, "chuveiro pingando frio", "chuveiro novo com água quente"),
    ("Suporte de TV", tv_antes, tv_depois, "TV encostada no chão", "TV na parede, nivelada"),
    ("Conserto de torneira", torneira_antes, torneira_depois, "torneira vazando", "torneira consertada"),
]
TODAS = [(a, b) for _, a, b, _, _ in ATIVIDADES] + [(final, None)]

def player():
    cenas = []
    for i, (nome, a, b, la, lb) in enumerate(ATIVIDADES):
        cenas.append(
            f'<div class="cena{" atual" if i == 0 else ""}" data-n="{i}">'
            f'{a().svg("antes", "Antes: " + la)}{b().svg("depois", "Depois: " + lb)}'
            f'<span class="cortina" aria-hidden="true"></span>'
            f'<span class="tag tag-antes">antes</span><span class="tag tag-depois">depois</span>'
            f'<p class="nome">{nome}</p></div>')
    cenas.append(f'<div class="cena fim" data-n="4">{final().svg("depois", "Caixa de ferramentas do Claudinho")}'
                 f'<p class="nome">…e muito mais. Fazemos tudo!</p></div>')
    nomes = [a[0] for a in ATIVIDADES] + ["Fazemos tudo"]
    pontos = "".join(f'<button type="button" class="ponto{" on" if i == 0 else ""}" data-ir="{i}" aria-label="Ver {n}"></button>'
                     for i, n in enumerate(nomes))
    return (f'<figure class="player" aria-label="Antes e depois dos serviços do Claudinho">'
            f'<div class="telas">{"".join(cenas)}</div><div class="pontos">{pontos}</div></figure>')
