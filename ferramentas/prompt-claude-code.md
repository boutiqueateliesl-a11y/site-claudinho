# Prompt para o Claude Code: site da Claudinho

> Como usar: abra o Claude Code numa pasta vazia, copie a pasta `site-claudinho` (deste projeto) para dentro dela como `referencia/`, e cole tudo o que está abaixo da linha.

---

Você vai criar o site (landing page + páginas de serviço) da **Claudinho**, um serviço de marido de aluguel e pequenos reparos em **Florianópolis, SC**. Responda e escreva todo o conteúdo em português do Brasil.

## Skills

Antes de começar, use as skills disponíveis nesta sessão:
- **frontend-design**: para a direção visual e para fugir de cara de template.
- **brand-identity-system** (plugin brand-studio), se estiver instalada: para fechar paleta, tipografia, mascote e regras de uso antes do código.
Se alguma não estiver instalada, siga em frente com as regras deste prompt.

## Conteúdo e SEO já prontos

Na pasta `referencia/` há uma versão funcional do site com todo o conteúdo e SEO local: `index.html`, 4 páginas de serviço, `sitemap.xml`, `robots.txt`, `main.js` e o gerador `ferramentas/gerar_site.py`. **Reaproveite todo o texto, bairros, FAQs, meta tags, JSON-LD (HomeAndConstructionBusiness, Service, FAQPage, BreadcrumbList) e o formulário que abre o WhatsApp.** O que muda é a identidade visual: a referência é azul-marinho e laranja; a nova é a descrita abaixo.

## A marca

- Bordão: "O Claude faz tudo, menos trocar seu chuveiro. Pra isso tem o Claudinho."
- Tom: vizinho prestativo, direto, bem-humorado, sem gíria demais.
- Promessa: o reparo pequeno que ninguém quer pegar, no mesmo dia ou no seguinte, com preço combinado antes.
- Mascote: um faz-tudo baixinho de macacão, boné e parafusadeira na mão, bigode simpático. Ele é o centro da identidade.
- **Importante:** a Claudinho não tem vínculo com a Anthropic. Não use o logo, a fonte, o símbolo nem o nome "Claude" fora do bordão. O laranja é o mesmo do Claude (#D97757), mas todo o resto da identidade (mascote, traço, fontes, pastéis) é próprio.

## Identidade visual

**Sensação:** feita à mão, amigável, quentinha, como um caderno de desenho de um bom ilustrador. Nada de visual corporativo ou de template de agência.

**Paleta (pastel, sobre off-white):**
| Papel | Cor |
|---|---|
| Fundo off-white (papel) | `#FBF6EE` |
| Laranja principal (botões, destaques, boné do mascote) | `#D97757` |
| Pêssego pastel (faixas e cartões) | `#FADCC8` |
| Azul-céu pastel (água, chuveiro, faixas alternadas) | `#CFE3F2` |
| Verde-menta pastel (selos de "feito", só detalhes) | `#D6EDDF` |
| Amarelo-manteiga pastel (destaques pontuais) | `#FBEBB5` |
| Tinta (texto e contornos) | `#2B2A33` |

Garanta contraste AA: texto escuro sobre o laranja, nunca branco fino.

Modo escuro: a mesma ideia à noite (fundo `#22212A`, pastéis um pouco mais escuros, laranja igual).

**Tipografia (Google Fonts, com suporte a acentos):**
- Títulos: **Fredoka** 600–700 (arredondada e simpática).
- Toques manuscritos (bordão, anotações, setinhas com texto): **Caveat** 600.
- Corpo: **Nunito** 400/700, 17px.

**Traço feito à mão:**
- Ilustrações em SVG inline com contorno de tinta `#2B2A33` levemente irregular (linhas tremidas, cantos imperfeitos), preenchimentos pastel chapados e uma sombra simples deslocada.
- Bordas de cartões e botões com aparência de desenho a mão: use **rough.js** (versão fixa) ou caminhos SVG irregulares; o botão principal pode ter "rabisco" de sublinhado.
- Detalhes desenhados: setinhas manuscritas apontando para o botão do WhatsApp, estrelinhas, gotinhas, parafusos soltos, rabiscos de sublinhado sob palavras-chave.
- Hero: o mascote em frente à **Ponte Hercílio Luz** e ao mar de Florianópolis, tudo no mesmo traço. Ícones dos 7 serviços (chuveiro, tomada, torneira, furadeira, móvel, rolo de pintura, lista) no mesmo estilo.
- Textura sutil de papel no fundo (SVG/CSS, leve, sem imagem pesada).

## Animações leves (e legais)

- Mascote pisca a cada poucos segundos e a parafusadeira dá uma "vibradinha" no hover.
- Gotinhas caindo do chuveiro na ilustração do hero, em loop lento.
- Sublinhados e setinhas se "desenhando" (stroke-dashoffset) quando entram na tela.
- Cartões de serviço levantam 2–4px e giram 1° no hover.
- Botão do WhatsApp com um pulinho suave a cada ~8s.
- Tudo com CSS/SVG (no máximo uma biblioteca pequena). **Todo o conteúdo visível no carregamento**, sem depender de scroll para aparecer. Desligue todas as animações com `prefers-reduced-motion`.

## Estrutura

1. Topo fixo: logo (rosto do mascote), menu (Serviços, Orçamento, Como funciona, Bairros, Dúvidas), botão WhatsApp.
2. Hero: H1 "Marido de aluguel em Florianópolis", subtítulo, bordão em Caveat, botões, selos de confiança, ilustração.
3. Serviços (7 categorias, 4 com página própria), com **Montagem de móveis sempre em primeiro**.
4. Bloco "Orçamento grátis no WhatsApp" desenhado como uma notinha. **Nenhum valor em reais no site**: todo orçamento é feito só pelo WhatsApp.
5. Como funciona em 4 passos, com setinhas manuscritas ligando os passos.
6. Por que o Claudinho / o que não fazemos.
7. Bairros por região (Centro, UFSC, Norte, Leste, Sul, Continente).
8. FAQ (acordeão).
9. Formulário de orçamento que abre o WhatsApp com a mensagem pronta.
10. Rodapé com contato, horário, serviços, bairros e o aviso de que não há vínculo com a Anthropic.
11. Botão flutuante do WhatsApp.

Páginas de serviço (mesmas URLs da referência): `montagem-de-moveis.html`, `trocar-chuveiro.html`, `instalar-suporte-tv.html`, `conserto-torneira-descarga.html`, cada uma com sua ilustração.

## Requisitos técnicos

- HTML/CSS/JS estático (ou Astro gerando estático), pronto para Netlify, Vercel ou Cloudflare Pages.
- Mobile first: perfeito em 360px; a maioria dos clientes vem do celular por anúncio.
- Lighthouse 95+ em Performance, Acessibilidade, Boas práticas e SEO. SVG inline, fontes com `display=swap`, nada de imagem pesada.
- Mantenha: um H1 por página, títulos e descrições com "Florianópolis", canonical, Open Graph (gere `og-claudinho.png` 1200x630 no novo estilo), JSON-LD, `sitemap.xml`, `robots.txt`, `lang="pt-BR"`.
- Deixe um ponto claro para colar o gtag.js (GA4 + Google Ads) e mantenha os eventos `contact_whatsapp` e `generate_lead` do `main.js`.
- Centralize em um só lugar: número do WhatsApp (placeholder `5548900000000`), domínio (placeholder `https://www.claudinho.com.br`) e horário (segunda a sábado, 8h às 18h).
- Não invente depoimentos, avaliações, número de clientes nem certificações.

## Entrega

1. Primeiro mostre um mini guia da identidade (paleta, fontes, mascote, 2 ícones, botão) numa página `marca.html` e espere meu ok.
2. Depois construa o site completo.
3. Rode um servidor local, confira no celular (360px) e no desktop, e me mostre prints.
4. Termine com um README curto: como trocar telefone e domínio, como publicar e como cadastrar no Google Search Console.
