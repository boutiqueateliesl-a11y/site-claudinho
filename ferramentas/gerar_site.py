#!/usr/bin/env python3
"""Gera o site estático da Claudinho (Florianópolis).

Para trocar telefone, domínio ou horário: edite as CONFIGURAÇÕES abaixo e rode
    python3 gerar_site.py
Os arquivos .html, sitemap.xml e robots.txt são gravados na pasta public/.
"""
import json, os, html, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# ===================== CONFIGURAÇÕES =====================
DOMINIO = "https://boutiqueateliesl-a11y.github.io/site-claudinho"   # trocar pelo domínio próprio quando registrar
WA = "5511942241008"                       # WhatsApp: 55 + DDD + número, só dígitos
TEL_VISIVEL = "(11) 94224-1008"           # como o número aparece no site
TEL_SCHEMA = "+55-11-94224-1008"
HORARIO = "Segunda a sábado, das 8h às 18h"
INSTAGRAM = ""                             # ex.: https://instagram.com/claudinho.floripa
PROMO = "Lançamento: 15% de desconto no primeiro serviço. Fale com o Claudinho no WhatsApp."
DATA = "2026-12-15"
# =========================================================

import hashlib
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public")
e = html.escape
VER = hashlib.md5(b"".join(open(os.path.join(OUT, f), "rb").read() for f in ("style.css", "main.js"))).hexdigest()[:8]

def wa_link(msg):
    from urllib.parse import quote
    return f"https://wa.me/{WA}?text={quote(msg)}"

WA_ICON = '<svg viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6c-2 0-4-.5-5.7-1.6l-.4-.2-3.9 1 1-3.8-.3-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1-.3-.1-.5-.2-.7.2l-1 1.2c-.2.2-.4.2-.7.1a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.1 1.1-1.1 2.7s1.2 3.2 1.3 3.4c.2.2 2.3 3.5 5.6 4.9 2.1.9 2.9 1 4 .8.6-.1 1.9-.8 2.2-1.5.3-.8.3-1.4.2-1.5l-.6-.3z"/></svg>'

INK = "#2B2A33"
LOGO = '''<svg viewBox="0 0 64 64" aria-hidden="true"><path d="M32 2.5c16 0 29.5 12.5 29 29.8C60.6 48 48 61.6 31.5 61.4 15 61.2 2.4 48.4 2.6 31.6 2.8 15.6 16 2.5 32 2.5z" fill="#D97757" stroke="#2B2A33" stroke-width="2.5"/>
<path d="M15.5 37c.3-9.5 7.6-16.8 16.6-16.6 9 .2 16.4 7.6 16.3 16.8-.1 9.3-7.6 16.6-16.6 16.5C22.6 53.6 15.2 46.4 15.5 37z" fill="#F6C9A4" stroke="#2B2A33" stroke-width="2.5"/>
<path d="M15.6 34c.6-9 7.6-15.6 16.4-15.5 8.6.1 15.6 6.8 16.2 15.6z" fill="#FBF6EE" stroke="#2B2A33" stroke-width="2.5" stroke-linejoin="round"/>
<path d="M31 31.5h22.5" stroke="#2B2A33" stroke-width="4" stroke-linecap="round"/>
<circle cx="26" cy="39" r="2.1" fill="#2B2A33"/><circle cx="38" cy="39" r="2.1" fill="#2B2A33"/>
<path d="M24 45.5q4-3.2 8 0q4-3.2 8 0q-4 3.3-8 1.2q-4 2.1-8-1.2z" fill="#6b4a35"/></svg>'''

# ícones: contorno de tinta + preenchimento pastel
def icon(body, fill="#FADCC8"):
    return (f'<svg viewBox="0 0 64 64" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true"><path d="M33 6c14 .5 26 10.5 25.4 26.5C57.8 47 47 58.6 31.5 58 16.6 57.4 5.6 46 6.2 31.2 6.8 16.6 18.6 5.5 33 6z" fill="{fill}" stroke="none"/>{body}</svg>')
ICONS = {
 "chuveiro": icon('<path d="M14 9h21.5a6.5 6.5 0 0 1 6.6 6.4v6.8"/><path d="M28.2 30.5c.4-4.6 6.6-8.2 13.9-8.1 7.5.1 13.5 3.8 13.7 8.4z" fill="#fff"/><path d="M34.5 37.5l-2 6M42.2 38v7M50 37.6l2.2 6M38.2 49.5l-1 4M46.4 49.6l1.1 4" stroke="#5E9BD1"/>', "#CFE3F2"),
 "eletrica": icon('<path d="M13 15.5c0-2 1.5-3.5 3.4-3.6l31.5-.4c2 0 3.6 1.6 3.6 3.6l.2 32.4c0 2-1.6 3.5-3.5 3.5l-31.7.2c-2 0-3.5-1.6-3.5-3.5z" fill="#fff"/><circle cx="25" cy="31" r="3" fill="#2B2A33"/><circle cx="39" cy="31.4" r="3" fill="#2B2A33"/><path d="M32 39.5v4.5"/>', "#FBEBB5"),
 "hidraulica": icon('<path d="M10 22.4h23.6a8.3 8.3 0 0 1 8.4 8.2v3.6"/><path d="M10.2 16v12.5"/><path d="M22 22.2V14h-6.2M22 14h8.2"/><path d="M42 42.4c0 4-3.1 7.3-3.1 7.3s-3-3.2-3-7.3a3 3 0 0 1 6.1 0z" fill="#CFE3F2"/><path d="M8.5 54.2c15.6.6 31.6-.4 47-.2"/>', "#D6EDDF"),
 "furar": icon('<path d="M10 22.6l29.6-.6 6.6 5.2-6.4 5.2L10.4 32z" fill="#D97757"/><path d="M46.2 27.2h11.6"/><path d="M18.4 32.4l-4.2 19.8 12.4-.2 2-19.6z" fill="#fff"/>', "#FADCC8"),
 "montagem": icon('<path d="M12.6 11.2l38.8-.6.6 43.6-39.6.4z" fill="#fff"/><path d="M32 10.8v43.6M12.8 40.2l39-.4"/><path d="M27 25.6v4.6M37 25.6v4.6"/><path d="M15 54.6v3.6M49.6 54.4v3.8"/>', "#FBEBB5"),
 "acabamento": icon('<path d="M10.4 13.6c0-2 1.6-3.6 3.6-3.6l28.6-.2c2 0 3.6 1.6 3.6 3.6v6.8c0 2-1.6 3.6-3.6 3.6l-28.6.2c-2 0-3.6-1.6-3.6-3.6z" fill="#D6EDDF"/><path d="M46.2 17h6v12.2l-22 .4v7.8"/><path d="M26 37.2l8.2-.2.4 18.4-8.4.2z" fill="#fff"/>', "#CFE3F2"),
 "pacote": icon('<path d="M14 12.4c0-1.6 1.4-2.8 3-2.8l30-.4c1.7 0 3 1.3 3 3l.4 41.2c0 1.6-1.3 2.9-3 2.9l-30.4.3c-1.6 0-3-1.3-3-3z" fill="#fff"/><path d="M24.4 10V6.2h15.6V10"/><path d="M21.6 24.4l3 3 6.2-6.2M21.6 36.4l3 3 6.2-6.2M21.6 48.2l3 3 6.2-6.2" stroke="#D97757"/><path d="M36 25.2h8M36 37.2h8M36 49h8"/>', "#FADCC8"),
}

def hangers():
    out = []
    for i in range(1, 16):
        t = i / 16
        x = 170 + 250 * t
        y = (1 - t) ** 2 * 200 + 2 * t * (1 - t) * 440 + t ** 2 * 200
        if y < 326:
            out.append(f'<path d="M{x:.1f} {y:.1f}L{x+0.6:.1f} 330"/>')
    return "".join(out)

def braco(x1, y1, x2, y2, cor, w=20):
    return (f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{INK}" stroke-width="{w+6}" stroke-linecap="round"/>'
            f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{cor}" stroke-width="{w}" stroke-linecap="round"/>')

HERO_SVG = f'''<svg viewBox="0 0 600 520" role="img" aria-labelledby="hero-t" class="cena">
<title id="hero-t">Desenho do Claudinho, faz-tudo de boné laranja e bigode, com um chuveiro numa mão e a parafusadeira na outra, em frente à Ponte Hercílio Luz em Florianópolis</title>
<defs><filter id="rabisco" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="4"/></filter>
<clipPath id="blob"><path d="M300 14c120-6 262 40 282 170 18 118-14 236-110 296-90 56-260 40-360 6C24 452 4 342 14 238 26 110 150 22 300 14z"/></clipPath></defs>
<g filter="url(#rabisco)">
<path d="M300 14c120-6 262 40 282 170 18 118-14 236-110 296-90 56-260 40-360 6C24 452 4 342 14 238 26 110 150 22 300 14z" fill="#CFE3F2"/>
<g clip-path="url(#blob)">
<circle cx="458" cy="178" r="54" fill="#FBEBB5" stroke="{INK}" stroke-width="3"/>
<path d="M-10 312c60-46 120-50 190-18 60-36 130-40 200-6 70-34 150-30 230 10v60H-10z" fill="#D6EDDF" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>
<g stroke="{INK}" stroke-width="2" fill="none" opacity=".7">{hangers()}</g>
<g fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"><path d="M170 200 Q295 440 420 200"/><path d="M10 318 Q100 272 170 200"/><path d="M420 200 Q500 270 600 322"/></g>
<g fill="#fff" stroke="{INK}" stroke-width="3" stroke-linejoin="round"><path d="M163 198l14-.4 1 148-15 .4z"/><path d="M413 198l14 .2-.4 148-14.6-.2z"/><path d="M157 191l26-.6.4 9-26 .4z"/><path d="M407 191l26 .2-.2 9-26-.2z"/></g>
<path d="M-10 328l620-2 .4 11-620 2z" fill="#fff" stroke="{INK}" stroke-width="3"/>
<path d="M-10 344h620v200H-10z" fill="#A9CDEA"/>
<g stroke="#fff" stroke-width="3.5" stroke-linecap="round"><path d="M70 372q18-6 36 0t36 0"/><path d="M420 384q18-6 36 0t36 0"/><path d="M240 404q14-5 28 0t28 0"/></g>
<path d="M-10 466c120-30 330-40 620-14v90H-10z" fill="#FADCC8" stroke="{INK}" stroke-width="3"/>
</g>
<path d="M300 14c120-6 262 40 282 170 18 118-14 236-110 296-90 56-260 40-360 6C24 452 4 342 14 238 26 110 150 22 300 14z" fill="none" stroke="{INK}" stroke-width="3.5"/>
<path d="M92 128q8 7 16 0M120 108q6 6 12 0" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>
<g stroke="{INK}" stroke-width="3" stroke-linejoin="round">
 <path d="M156 452l108-1 .4 14-108 .6z" fill="#D97757"/><path d="M160 465l100-.4-1.4 40-97 .6z" fill="#FBEBB5"/>
 <path d="M190 451v-10l40-.4v10" fill="none" stroke-width="4"/>
 <path d="M236 448l14-28" stroke-width="9" stroke-linecap="round"/><path d="M236 448l14-28" stroke="#fff" stroke-width="4" stroke-linecap="round"/><circle cx="251" cy="415" r="8" fill="none" stroke-width="5"/>
</g>
<ellipse cx="330" cy="505" rx="76" ry="8" fill="{INK}" opacity=".15"/>
</g>
<g stroke="{INK}" stroke-width="3" stroke-linejoin="round">
 <path d="M296 438h30l.6 52h-30z" fill="#8DB8E0"/><path d="M334 438h30l-.4 52h-30z" fill="#8DB8E0"/>
 <path d="M288 486c0-4 3-6 7-6h32c3 0 4 3 4 6v12c0 3-2 5-5 5h-33c-3 0-5-2-5-5z" fill="#6b5148"/><path d="M330 486c0-4 3-6 7-6h32c3 0 4 3 4 6v12c0 3-2 5-5 5h-33c-3 0-5-2-5-5z" fill="#6b5148"/>
 <path d="M288 352c0-12 10-21 22-21h40c12 0 22 9 22 21v40c0 6-4 12-10 12h-64c-6 0-10-6-10-12z" fill="#fff"/>
 <path d="M292 396c0-3 2-5 5-5h66c3 0 5 2 5 5v40c0 7-5 12-12 12h-52c-7 0-12-5-12-12z" fill="#8DB8E0"/>
 <path d="M302 352h56l.4 46h-56.8z" fill="#8DB8E0"/>
 <path d="M318 362h24l-.4 18h-23.6z" fill="#CFE3F2"/>
 <path d="M304 352l-8-16M356 352l8-16" fill="none" stroke-width="7" stroke-linecap="round"/>
 <circle cx="306" cy="356" r="4" fill="#D97757"/><circle cx="354" cy="356" r="4" fill="#D97757"/>
</g>
<g fill="none">{braco(292,346,264,302,"#fff")}{braco(264,302,254,268,"#F6C9A4",15)}</g>
<g stroke="{INK}" stroke-width="3" stroke-linejoin="round">
 <path d="M250 254v-40" stroke-width="10" stroke-linecap="round"/><path d="M250 254v-40" stroke="#E7ECF2" stroke-width="5" stroke-linecap="round"/>
 <path d="M214 214c0-8 16-14 36-14s36 6 36 14z" fill="#E7ECF2"/><path d="M214 214h72" />
 <circle cx="252" cy="260" r="12" fill="#F6C9A4"/>
</g>
<g class="gotas" fill="#5E9BD1"><path class="g1" d="M228 226q-3.5 7 0 9.5q3.5-2.5 0-9.5z"/><path class="g2" d="M246 228q-3.5 7 0 9.5q3.5-2.5 0-9.5z"/><path class="g3" d="M266 226q-3.5 7 0 9.5q3.5-2.5 0-9.5z"/></g>
<g fill="none">{braco(368,346,392,384,"#fff")}{braco(392,384,400,408,"#F6C9A4",15)}</g>
<g class="broca" stroke="{INK}" stroke-width="3" stroke-linejoin="round">
 <path d="M392 404c0-7 5-12 12-12h42c7 0 12 5 12 12v4c0 7-5 12-12 12h-42c-7 0-12-5-12-12z" fill="#D97757"/>
 <path d="M450 397h12v18h-12z" fill="#FBEBB5"/><path d="M462 406h26" stroke-width="7" stroke-linecap="round"/><path d="M462 406h26" stroke="#E7ECF2" stroke-width="2.5" stroke-linecap="round"/>
 <path d="M399 414h18l2 40h-20z" fill="#5d5a6b"/><path d="M392 450h32l.4 13h-32.4z" fill="#5d5a6b"/>
 <circle cx="404" cy="416" r="12" fill="#F6C9A4"/>
</g>
<g stroke="{INK}" stroke-width="3" stroke-linejoin="round">
 <path d="M318 318h24v18h-24z" fill="#F6C9A4"/>
 <circle cx="282" cy="292" r="9" fill="#F6C9A4"/><circle cx="378" cy="292" r="9" fill="#F6C9A4"/>
 <path d="M282 289c0-27 21-49 48-49s49 21 48 49c-1 26-22 47-48 47s-48-21-48-47z" fill="#F6C9A4"/>
 <path d="M282.4 281c1-26 22-45 48-45 26.5 0 46.6 19.6 47.4 45z" fill="#D97757"/>
 <path d="M330 278h78" stroke-width="13" stroke-linecap="round"/><path d="M330 278h78" stroke="#D97757" stroke-width="7" stroke-linecap="round"/>
 <path d="M298 256q8-10 20-13" fill="none" stroke="#FBF6EE" stroke-width="4" stroke-linecap="round"/>
</g>
<g class="olhos" fill="{INK}"><ellipse cx="314" cy="297" rx="4.6" ry="5.2"/><ellipse cx="348" cy="297" rx="4.6" ry="5.2"/></g>
<circle cx="303" cy="312" r="7" fill="#F2A08C" opacity=".6"/><circle cx="359" cy="312" r="7" fill="#F2A08C" opacity=".6"/>
<path d="M306 315q12-10 24 0q12-10 24 0q-12 10-24 3q-12 7-24-3z" fill="#6b4a35" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>
<path d="M319 326q11 8 22 0" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>
</svg>'''

# ---------- dados ----------
SERVICOS_HOME = [
 ("montagem", "Montagem de móveis", "Guarda-roupa, cômoda, rack, berço e escrivaninha de caixa.", "montagem-de-moveis.html"),
 ("chuveiro", "Trocar chuveiro", "Chuveiro novo, resistência queimada ou chuveiro que não esquenta.", "trocar-chuveiro.html"),
 ("eletrica", "Elétrica leve", "Tomada, interruptor, lâmpada, luminária e ventilador de teto.", None),
 ("hidraulica", "Hidráulica leve", "Torneira, sifão, rabicho, descarga, vedação de vaso e filtro.", "conserto-torneira-descarga.html"),
 ("furar", "Furar e fixar", "Suporte de TV, prateleira, quadro, espelho, cortina, persiana e varal de teto.", "instalar-suporte-tv.html"),
 ("acabamento", "Acabamento", "Rejunte, silicone de box e pia, retoque de pintura, fechadura e maçaneta.", None),
 ("pacote", "Pacotes", "Mudança nova (apê novo pronto pra morar) e Lista da casa (meio período, várias pendências).", None),
]


BAIRROS = [
 ("Centro", "Centro, Agronômica, José Mendes, Prainha, Saco dos Limões"),
 ("Região da UFSC", "Trindade, Pantanal, Carvoeira, Córrego Grande, Santa Mônica, Itacorubi, João Paulo"),
 ("Norte da Ilha", "Santo Antônio de Lisboa, Cacupé, Jurerê, Canasvieiras, Ingleses, Rio Vermelho"),
 ("Leste da Ilha", "Lagoa da Conceição, Barra da Lagoa, Canto da Lagoa"),
 ("Sul da Ilha", "Campeche, Rio Tavares, Morro das Pedras, Armação, Costeira do Pirajubaé, Tapera, Ribeirão da Ilha"),
 ("Continente", "Estreito, Coqueiros, Capoeiras, Abraão, Balneário, Jardim Atlântico, Itaguaçu"),
]
TODOS_BAIRROS = [b.strip() for _, l in BAIRROS for b in l.split(",")]

FAQ_HOME = [
 ("Quanto custa um marido de aluguel em Florianópolis?",
  "Depende do serviço. Mande uma foto ou uma descrição pelo WhatsApp e o Claudinho responde com o orçamento fechado, sem compromisso, antes de ir até você."),
 ("Vocês atendem no mesmo dia?",
  "Sim, quando há horário na agenda. O normal é atender no mesmo dia ou no dia seguinte. Atendimento em sábado e domingo também é possível, combinado pelo WhatsApp."),
 ("O material está incluso no preço?",
  "Não. Os preços são de mão de obra. Você pode comprar o material, ou o Claudinho compra e repassa o valor com nota."),
 ("Quais bairros de Florianópolis vocês atendem?",
  "Toda a Ilha e o Continente: Centro, Trindade, Itacorubi, Córrego Grande, Lagoa da Conceição, Campeche, Ingleses, Canasvieiras, Jurerê, Estreito, Coqueiros e muitos outros. Bairros mais distantes podem ter taxa de deslocamento, sempre combinada antes."),
 ("Quais são as formas de pagamento?",
  "Pix ou cartão na hora, por maquininha ou link de pagamento."),
 ("Sai mais barato juntar vários serviços?",
  "Sim. Juntar vários serviços na mesma visita sai mais em conta. Para uma lista grande de pendências, peça o pacote Lista da casa, uma visita de meio período."),
 ("O que o Claudinho não faz?",
  "Obra, reforma de banheiro inteiro, troca de fiação ou quadro elétrico, gás, telhado e trabalho em altura sem equipamento. Nesses casos indicamos um profissional parceiro de confiança."),
]

PAGINAS = [
 dict(slug="montagem-de-moveis.html", icon="montagem",
  title="Montador de móveis em Florianópolis | Claudinho",
  desc="Montagem de guarda-roupa, cômoda, rack, berço e escrivaninha em Florianópolis. Mande a foto ou o link do móvel e receba o preço fechado antes.",
  h1="Montagem de móveis em Florianópolis", nome="Montagem de móveis", preco="120",
  intro="Móvel novo na caixa e manual de 40 páginas? O Claudinho monta guarda-roupa, cômoda, rack, berço e escrivaninha, e fixa na parede quando o móvel pede.",
  inclui=["Montagem completa seguindo o manual do fabricante", "Fixação na parede contra tombamento, quando o móvel pede", "Ajuste de portas, gavetas e puxadores", "Preço fechado antes, a partir do link ou da foto do móvel"],
  nao=["Móveis planejados sob medida", "Marcenaria ou alteração do móvel"],
  faq=[("Quanto custa montar um móvel em Florianópolis?", "Depende do tamanho do móvel. Mande a foto ou o link do produto pelo WhatsApp e o orçamento vem fechado, sem compromisso."),
       ("Posso mandar o link do móvel para orçamento?", "Sim. Com o link ou o nome do modelo já dá para fechar o preço pelo WhatsApp."),
       ("Vocês montam berço?", "Sim, montamos berço e conferimos a firmeza de todas as peças.")],
  wa="Olá, Claudinho! Quero montar um móvel. Meu bairro é: "),
 dict(slug="trocar-chuveiro.html", icon="chuveiro",
  title="Trocar chuveiro em Florianópolis | Claudinho, marido de aluguel",
  desc="Troca de chuveiro e de resistência em Florianópolis, no mesmo dia ou no seguinte. Orçamento grátis pelo WhatsApp, com preço fechado antes.",
  h1="Troca de chuveiro em Florianópolis", nome="Troca de chuveiro", preco="150",
  intro="Chuveiro queimou, não esquenta ou você comprou um novo? O Claudinho troca para você com o preço combinado antes. Foi esse serviço que deu nome à marca: o Claude faz tudo, menos trocar seu chuveiro.",
  inclui=["Retirada do chuveiro antigo", "Instalação do chuveiro novo no ponto que já existe", "Vedação da rosca para não pingar", "Teste de água e de aquecimento", "Troca só da resistência, se o chuveiro estiver bom"],
  nao=["Criar ponto novo de chuveiro", "Trocar fiação, disjuntor ou quadro elétrico (indicamos eletricista parceiro)"],
  faq=[("Quanto custa trocar um chuveiro em Florianópolis?", "Depende do chuveiro e do estado do ponto. Mande uma foto pelo WhatsApp e o orçamento vem fechado, sem compromisso."),
       ("Qual voltagem de chuveiro eu compro?", "Em Florianópolis a tensão mais comum nas casas é 220 V, mas confira na etiqueta do chuveiro antigo ou no quadro de luz antes de comprar. Se tiver dúvida, mande uma foto no WhatsApp."),
       ("Quanto tempo demora a troca?", "Normalmente menos de 1 hora quando o ponto e a fiação estão em bom estado.")],
  wa="Olá, Claudinho! Quero trocar um chuveiro. Meu bairro é: "),
 dict(slug="instalar-suporte-tv.html", icon="furar",
  title="Instalar suporte de TV em Florianópolis | Claudinho",
  desc="Instalação de suporte de TV, prateleira, nicho, quadro, cortina e varal de teto em Florianópolis. Preço fechado antes, atendimento no mesmo dia ou no seguinte.",
  h1="Instalação de suporte de TV em Florianópolis", nome="Instalação de suporte de TV", preco="180",
  intro="TV no chão esperando suporte, prateleira encostada na parede, cortina que nunca foi pendurada? O Claudinho fura, nivela e fixa com a bucha certa para a sua parede.",
  inclui=["Furação em alvenaria ou drywall, com a bucha adequada", "Nivelamento e fixação do suporte", "Instalação da TV no suporte", "Organização básica dos cabos com abraçadeira", "Também: prateleira, nicho, quadro, espelho, cortina, persiana e varal de teto"],
  nao=["Embutir fiação ou passar tubulação dentro da parede", "Instalação em altura sem equipamento adequado"],
  faq=[("Quanto custa instalar um suporte de TV em Florianópolis?", "Depende do tamanho da TV e do tipo de parede. Mande uma foto pelo WhatsApp e o orçamento vem fechado. O suporte não está incluso."),
       ("Vocês instalam em parede de drywall?", "Sim, com bucha própria para drywall. Para TVs grandes, a fixação é feita nos montantes da estrutura."),
       ("Qual suporte eu compro?", "Confira o tamanho e o padrão VESA da sua TV (fica no manual ou atrás da TV) e escolha um suporte que aguente o peso dela. Na dúvida, mande o modelo pelo WhatsApp.")],
  wa="Olá, Claudinho! Quero instalar um suporte de TV. Meu bairro é: "),
 dict(slug="conserto-torneira-descarga.html", icon="hidraulica",
  title="Conserto de torneira, descarga e sifão em Florianópolis | Claudinho",
  desc="Pequenos reparos hidráulicos em Florianópolis: troca de torneira, sifão e rabicho, conserto de descarga, vedação de vaso e instalação de filtro. Preço fechado antes.",
  h1="Conserto de torneira e descarga em Florianópolis", nome="Pequenos reparos hidráulicos", preco="120",
  intro="Torneira pingando, descarga que não para de correr, sifão vazando embaixo da pia? O Claudinho resolve os pequenos reparos hidráulicos com preço combinado antes.",
  inclui=["Troca de torneira, sifão e rabicho", "Conserto de descarga e caixa acoplada", "Vedação de vaso sanitário", "Instalação de filtro de água", "Silicone de pia e box"],
  nao=["Vazamento dentro da parede ou troca de tubulação", "Obra ou reforma de banheiro inteiro (indicamos parceiro)"],
  faq=[("Quanto custa consertar uma descarga em Florianópolis?", "Depende do defeito. Mande uma foto pelo WhatsApp e o orçamento vem fechado. As peças são compradas por você ou repassadas com nota."),
       ("Vocês trocam torneira?", "Sim, torneira de pia, tanque e banheiro. O orçamento sai pelo WhatsApp com uma foto."),
       ("E se o vazamento for dentro da parede?", "Aí precisa de encanador com quebra de parede, que a Claudinho não faz. Indicamos um profissional parceiro de confiança.")],
  wa="Olá, Claudinho! Preciso de um reparo hidráulico. Meu bairro é: "),
]

# ---------- partes comuns ----------
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Caveat:wght@600;700&family=Outfit:wght@500;600;700&family=Nunito:wght@400;700;800&display=swap" rel="stylesheet">'

GTAG_NOTE = '''<!-- Google Analytics 4 / Google Ads: cole aqui o código gtag.js da sua conta.
     main.js já envia os eventos "contact_whatsapp" e "generate_lead" quando gtag existir. -->'''

def negocio_schema():
    return {
     "@context": "https://schema.org", "@type": "HomeAndConstructionBusiness",
     "@id": DOMINIO + "/#negocio", "name": "Claudinho Marido de Aluguel",
     "description": "Marido de aluguel e pequenos reparos domésticos em Florianópolis: troca de chuveiro, suporte de TV, montagem de móveis, elétrica e hidráulica leve.",
     "url": DOMINIO + "/", "telephone": TEL_SCHEMA,
     "image": DOMINIO + "/og-claudinho.png", "logo": DOMINIO + "/favicon.svg",
     "address": {"@type": "PostalAddress", "addressLocality": "Florianópolis", "addressRegion": "SC", "addressCountry": "BR"},
     "areaServed": [{"@type": "City", "name": "Florianópolis"}] + [{"@type": "Place", "name": f"{b}, Florianópolis"} for b in TODOS_BAIRROS],
     "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"], "opens": "08:00", "closes": "18:00"}],
     "paymentAccepted": "Pix, cartão de crédito, cartão de débito", "currenciesAccepted": "BRL",
     **({"sameAs": [INSTAGRAM]} if INSTAGRAM else {}),
    }

def faq_schema(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}

def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + '</script>'

def head(title, desc, path, schemas, search):
    url = DOMINIO + "/" + ("" if path == "index.html" else path)
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="claude:search" content="{e(search)}">
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow">
<meta name="geo.region" content="BR-SC"><meta name="geo.placename" content="Florianópolis">
<meta property="og:type" content="website"><meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="Claudinho Marido de Aluguel">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{DOMINIO}/og-claudinho.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#D97757">
<meta name="color-scheme" content="only light">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
{FONTS}
<link rel="stylesheet" href="style.css?v={VER}">
{GTAG_NOTE}
{"".join(ld(s) for s in schemas)}
</head>
<body data-wa="{WA}">
<header class="top"><div class="wrap">
<a class="logo" href="index.html" aria-label="Claudinho, página inicial">{LOGO}<span>Claudinho<small>marido de aluguel em Floripa</small></span></a>
<nav class="menu" aria-label="Principal"><a href="index.html#servicos">Serviços</a><a href="index.html#orcamento">Orçamento</a><a href="index.html#como">Como funciona</a><a href="index.html#bairros">Bairros</a><a href="index.html#duvidas">Dúvidas</a></nav>
<a class="btn wa" href="{wa_link("Olá, Claudinho! Quero um orçamento.")}">{WA_ICON}WhatsApp</a>
</div></header>
<main>'''

def footer():
    links = "".join(f'<p><a href="{p["slug"]}">{e(p["nome"])} em Florianópolis</a></p>' for p in PAGINAS)
    insta = f'<p><a href="{INSTAGRAM}">Instagram</a></p>' if INSTAGRAM else ""
    return f'''</main>
<footer class="band"><div class="wrap">
<div><h3>Claudinho Marido de Aluguel</h3><p>Pequenos reparos domésticos com preço fechado antes. Atendimento em domicílio em Florianópolis, SC.</p></div>
<div><h3>Contato</h3><p>WhatsApp: <a href="https://wa.me/{WA}">{TEL_VISIVEL}</a></p><p>{HORARIO}</p>{insta}</div>
<div><h3>Serviços</h3>{links}</div>
<div><h3>Atendemos</h3><p>Ilha e Continente: Centro, Trindade, Itacorubi, Lagoa da Conceição, Campeche, Ingleses, Canasvieiras, Jurerê, Estreito, Coqueiros e região.</p></div>
</div><p class="wrap note" style="margin-top:24px">© <span id="ano">2026</span> Claudinho. A Claudinho não tem vínculo com a Anthropic; o bordão é só uma piada com o nome.</p></footer>
<a class="wafloat" href="{wa_link("Olá, Claudinho! Quero um orçamento.")}" aria-label="Chamar o Claudinho no WhatsApp" >{WA_ICON}</a>
<script src="main.js?v={VER}" defer></script>
</body>
</html>
'''

def faq_html(faq):
    return "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faq)

def form_html(servico_padrao=""):
    opts = ["Trocar chuveiro", "Trocar resistência", "Suporte de TV", "Prateleira, quadro ou cortina", "Montagem de móveis", "Torneira, sifão ou descarga", "Tomada, lâmpada ou ventilador", "Fechadura", "Pacote Lista da casa", "Outro"]
    o = "".join(f'<option{" selected" if x == servico_padrao else ""}>{x}</option>' for x in opts)
    return f'''<form class="orc" id="orc">
<label for="o-nome">Seu nome<input id="o-nome" name="nome" autocomplete="name" required></label>
<label for="o-bairro">Bairro<input id="o-bairro" name="bairro" list="lista-bairros" placeholder="ex.: Trindade" required></label>
<datalist id="lista-bairros">{"".join(f'<option value="{b}">' for b in TODOS_BAIRROS)}</datalist>
<label for="o-servico" class="full">Serviço<select id="o-servico" name="servico">{o}</select></label>
<label for="o-desc" class="full">Conte rapidinho o que precisa<textarea id="o-desc" name="desc" placeholder="ex.: chuveiro 220 V já comprado, banheiro do apartamento"></textarea></label>
<div class="full"><button class="btn wa" type="submit">{WA_ICON}Pedir orçamento no WhatsApp</button>
<p class="note">Abre o WhatsApp com a mensagem pronta. Mande uma foto do serviço e o preço vem fechado.</p></div>
</form>'''

TAREFAS = ['Montar o guarda-roupa', 'Trocar o chuveiro', 'Trocar a torneira', 'Trocar a maçaneta', 'Instalar o suporte da TV', 'Pintar o apartamento', 'Pendurar os quadros', 'Instalar a cortina', 'Trocar a tomada', 'Consertar a descarga']

def bloco():
    def item(t):
        return ('<li><span class="caixa" aria-hidden="true"><svg viewBox="0 0 30 30"><path class="q" d="M4 5.5L26 4l1 22-22 1.2z"/>'
                '<path class="v" pathLength="100" d="M7.5 15.5l5.5 6.5L26.5 5"/></svg></span>'
                f'<span class="txt">{t}<svg class="risco2" viewBox="0 0 100 10" preserveAspectRatio="none" aria-hidden="true">'
                '<path pathLength="100" d="M0 6.5C22 3.5 48 7.5 72 4.5S94 5 100 4"/></svg></span></li>')
    folhas = ""
    for n, (titulo, lote) in enumerate([("Pra resolver em casa:", TAREFAS[:5]), ("E ainda:", TAREFAS[5:])]):
        folhas += (f'<div class="folha{" cima" if n == 0 else ""}"><p class="bloco-titulo">{titulo}<span class="pag">{n + 1}/2</span></p>'
                   f'<ul class="lista">{"".join(item(t) for t in lote)}</ul><p class="carimbo" aria-hidden="true">Feito!</p></div>')
    return ('<figure class="bloco" aria-label="Lista de tarefas da casa que o Claudinho resolve">'
            f'<span class="espiral" aria-hidden="true"></span><div class="folhas">{folhas}</div></figure>')

# ---------- home ----------
def home():
    svcs = "".join(
        (f'<a class="svc" href="{href}">' if href else '<div class="svc">') +
        f'{ICONS[ic]}<h3>{e(t)}</h3><p>{e(d)}</p>' + ('<span class="more">Ver detalhes e preço</span></a>' if href else '</div>')
        for ic, t, d, href in SERVICOS_HOME)
    bairros = "".join(f"<div><h3>{e(r)}</h3><p>{e(l)}</p></div>" for r, l in BAIRROS)
    servicos_schema = {"@context": "https://schema.org", "@type": "OfferCatalog", "name": "Serviços da Claudinho em Florianópolis",
        "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": t, "description": d, "areaServed": "Florianópolis"}} for _, t, d, _ in SERVICOS_HOME]}
    neg = negocio_schema(); neg["hasOfferCatalog"] = servicos_schema; del servicos_schema["@context"]
    h = head("Marido de aluguel em Florianópolis | Claudinho, pequenos reparos",
             "Marido de aluguel em Florianópolis: chuveiro, suporte de TV, montagem de móveis, torneira e descarga. Preço fechado antes, atendimento no mesmo dia ou no seguinte.",
             "index.html", [neg, faq_schema(FAQ_HOME)],
             "Site de um serviço de marido de aluguel e pequenos reparos domésticos. Mostra serviços, tabela de preços, bairros atendidos, perguntas frequentes e um formulário que abre o WhatsApp. Visual off-white com cores pastel, laranja e desenhos com traço feito à mão de um faz-tudo de boné em frente a uma ponte pênsil.")
    body = f'''
<section class="band hero"><div class="wrap">
<h1>Marido de aluguel em <span class="risco">Florianópolis<svg viewBox="0 0 300 20" preserveAspectRatio="none" aria-hidden="true"><path d="M4 14c60-8 140-11 292-6" /></svg></span></h1>
<div class="hero-grid">
{bloco()}
<div class="txt">
<p class="quote">O Claude faz tudo, menos trocar seu chuveiro. Pra isso tem o Claudinho.”</p>
<div class="ctas"><a class="btn wa" href="{wa_link("Olá, Claudinho! Quero um orçamento.")}">{WA_ICON}Chamar no WhatsApp</a><a class="btn ghost" href="#servicos">Ver serviços</a></div>
<p class="seta"><svg viewBox="0 0 60 40" aria-hidden="true"><path d="M54 34C40 32 22 26 12 8M12 8l-1 12M12 8l11 4"/></svg>manda uma foto que o orçamento vem fechado!</p>
<ul class="trust"><li>Orçamento grátis</li><li>Foto do antes e depois</li><li>Pix ou cartão</li><li>Ilha e Continente</li></ul>
</div>
</div>
</div></section>

<section class="band" id="servicos"><div class="wrap">
<h2>Pequenos reparos em casa, sem dor de cabeça</h2>
<p class="lead">Serviços rápidos, de até 2 horas, para apartamento, casa, pequeno comércio e imobiliária em Florianópolis.</p>
<div class="grid">{svcs}</div>
</div></section>

<section class="band peach" id="como-orcar"><div class="wrap two">
<div><h2>Orçamento grátis, direto no WhatsApp</h2>
<p class="lead">Cada casa é de um jeito, então o Claudinho não chuta preço. Você manda uma foto, ele responde com o valor fechado, por escrito, antes de sair de casa.</p>
<a class="btn wa" href="{wa_link("Olá, Claudinho! Quero um orçamento. Vou mandar uma foto.")}">{WA_ICON}Pedir orçamento</a></div>
<div class="nota"><ul class="ticks"><li>Sem compromisso: só fecha se gostar do valor</li><li>Preço combinado antes, sem surpresa na hora de pagar</li><li>Material por sua conta ou repassado com nota</li><li>Vários serviços na mesma visita saem mais em conta</li><li>Pix ou cartão na hora</li></ul></div>
</div></section>

<section class="band" id="como"><div class="wrap">
<h2>Como funciona</h2>
<div class="steps">
<div><h3>Manda uma foto no WhatsApp</h3><p>Conte o que precisa e o bairro. Uma foto do chuveiro, da parede ou do móvel já ajuda muito.</p></div>
<div><h3>Recebe o preço fechado</h3><p>Orçamento por escrito, com valor e horário. Sem surpresa na hora de pagar.</p></div>
<div><h3>O Claudinho vai e resolve</h3><p>No horário combinado, com ferramenta própria. Foto do antes e depois em todo atendimento.</p></div>
<div><h3>Paga só no final</h3><p>Pix ou cartão, com tudo funcionando e testado na sua frente.</p></div>
</div>
</div></section>

<section class="band mint"><div class="wrap two">
<div class="box"><h2>Por que chamar o Claudinho</h2>
<ul class="ticks"><li>Pontualidade e horário combinado por escrito</li><li>Preço fechado por serviço, sem cobrança por surpresa</li><li>Foto do antes e depois de todo trabalho</li><li>Atendimento simpático, de vizinho prestativo</li><li>Orçamento grátis e sem compromisso</li></ul></div>
<div class="box"><h2>O que a gente não faz</h2>
<p>Para sua segurança, alguns serviços ficam com especialistas. Nesses casos indicamos um parceiro de confiança.</p>
<ul class="ticks no"><li>Obra e reforma de banheiro inteiro</li><li>Troca de fiação ou quadro elétrico</li><li>Gás e telhado</li><li>Trabalho em altura sem equipamento</li></ul></div>
</div></section>

<section class="band" id="bairros"><div class="wrap">
<h2>Atendemos toda Florianópolis</h2>
<p class="lead">Da Ilha ao Continente. Bairros mais distantes podem ter taxa de deslocamento, sempre avisada antes.</p>
<div class="regions">{bairros}</div>
</div></section>

<section class="band sky" id="duvidas"><div class="wrap">
<h2>Perguntas frequentes</h2>
{faq_html(FAQ_HOME)}
</div></section>

<section class="band peach" id="orcamento"><div class="wrap">
<h2>Peça seu orçamento</h2>
<p class="lead">Preencha e o WhatsApp abre com a mensagem pronta. Ou chame direto: {TEL_VISIVEL}.</p>
{form_html()}
</div></section>
'''
    return h + body + footer()

# ---------- páginas de serviço ----------
FORM_PADRAO = {"trocar-chuveiro.html": "Trocar chuveiro", "instalar-suporte-tv.html": "Suporte de TV",
               "montagem-de-moveis.html": "Montagem de móveis", "conserto-torneira-descarga.html": "Torneira, sifão ou descarga"}

def pagina(p):
    svc_schema = {"@context": "https://schema.org", "@type": "Service", "name": p["nome"], "serviceType": p["nome"],
        "provider": {"@id": DOMINIO + "/#negocio"}, "areaServed": {"@type": "City", "name": "Florianópolis"}}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Início", "item": DOMINIO + "/"},
        {"@type": "ListItem", "position": 2, "name": p["nome"], "item": DOMINIO + "/" + p["slug"]}]}
    h = head(p["title"], p["desc"], p["slug"], [negocio_schema(), svc_schema, crumbs, faq_schema(p["faq"])],
             f"Página de serviço de {p['nome'].lower()} de um marido de aluguel. Mostra preço, o que está incluso, perguntas frequentes e um formulário que abre o WhatsApp. Visual off-white, pastel e laranja com traço feito à mão.")
    outros = "".join(f'<a href="{o["slug"]}">{e(o["nome"])}</a>' for o in PAGINAS if o is not p)
    body = f'''
<section class="band hero svc-hero"><div class="wrap">
<div class="txt">
<p class="crumbs"><a href="index.html">Início</a> › {e(p["nome"])}</p>
<h1>{e(p["h1"])}</h1>
<p class="lead">{e(p["intro"])}</p>
<p class="price-tag"><b>Orçamento grátis</b> pelo WhatsApp</p>
<div class="ctas"><a class="btn wa" href="{wa_link(p["wa"])}">{WA_ICON}Pedir orçamento no WhatsApp</a></div>
<ul class="trust"><li>Preço fechado antes</li><li>Mesmo dia ou dia seguinte</li><li>Pix ou cartão</li></ul>
</div>
<div class="pic big-icon">{ICONS[p["icon"]]}</div>
</div></section>

<section class="band"><div class="wrap two">
<div class="box"><h2>O que está incluso</h2><ul class="ticks">{"".join(f"<li>{e(x)}</li>" for x in p["inclui"])}</ul></div>
<div class="box"><h2>O que não entra</h2><ul class="ticks no">{"".join(f"<li>{e(x)}</li>" for x in p["nao"])}</ul>
<p class="note">Material por sua conta ou repassado com nota. Orçamento grátis e sem compromisso pelo WhatsApp.</p></div>
</div></section>

<section class="band sky"><div class="wrap">
<h2>Dúvidas sobre {e(p["nome"].lower())}</h2>
{faq_html(p["faq"])}
</div></section>

<section class="band"><div class="wrap">
<h2>Atendemos em toda Florianópolis</h2>
<p class="lead">{e(", ".join(TODOS_BAIRROS[:24]))} e região.</p>
<h3 style="margin-top:28px">Outros serviços</h3>
<div class="links"><a href="index.html#servicos">Todos os serviços</a>{outros}</div>
</div></section>

<section class="band peach" id="orcamento"><div class="wrap">
<h2>Peça seu orçamento</h2>
<p class="lead">Preencha e o WhatsApp abre com a mensagem pronta. Ou chame direto: {TEL_VISIVEL}.</p>
{form_html(FORM_PADRAO.get(p["slug"], ""))}
</div></section>
'''
    return h + body + footer()

def main():
    files = {"index.html": home()}
    for p in PAGINAS:
        files[p["slug"]] = pagina(p)
    for name, content in files.items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(content)
    with open(os.path.join(OUT, "favicon.svg"), "w", encoding="utf-8") as f:
        f.write(LOGO.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" '))
    # imagem de compartilhamento 1200x630 (precisa de: pip install cairosvg)
    from cenas import montagem_depois
    hero = montagem_depois().svg().replace('<svg class="" viewBox="0 0 400 300" aria-hidden="true">', '<svg x="430" y="40" width="740" height="555" viewBox="0 0 400 300">')
    og = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630">
<rect width="1200" height="630" fill="#FBF6EE"/>
<g font-family="Nunito Sans, DejaVu Sans, sans-serif" font-weight="800" fill="#2B2A33">
<text x="56" y="120" font-size="40" fill="#D97757">Claudinho</text>
<text x="56" y="230" font-size="58">Marido de</text><text x="56" y="300" font-size="58">aluguel em</text><text x="56" y="370" font-size="58">Florianópolis</text>
<text x="56" y="450" font-size="23" font-weight="700" fill="#5b5866">Chuveiro, suporte de TV, móveis</text>
<text x="56" y="488" font-size="23" font-weight="700" fill="#5b5866">e pequenos reparos</text>
<rect x="56" y="530" width="330" height="54" rx="27" fill="#D97757"/><text x="221" y="566" font-size="24" fill="#2B2A33" text-anchor="middle">Preço fechado antes</text>
</g>{hero}</svg>'''
    try:
        import cairosvg
        cairosvg.svg2png(bytestring=og.encode(), write_to=os.path.join(OUT, "og-claudinho.png"))
    except Exception as ex:
        print("Imagem og-claudinho.png não gerada:", ex)
    urls = "".join(f"<url><loc>{DOMINIO}/{'' if n == 'index.html' else n}</loc><lastmod>{DATA}</lastmod></url>" for n in files)
    with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {DOMINIO}/sitemap.xml\n")
    print("Gerado:", ", ".join(files))

if __name__ == "__main__":
    main()
