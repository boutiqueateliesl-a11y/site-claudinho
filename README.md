# Site da Claudinho

Site estático da Claudinho, marido de aluguel em Florianópolis.

- `public/`: o site publicado (o Netlify serve esta pasta).
- `ferramentas/gerar_site.py`: gera as páginas. Telefone, domínio e horário ficam no topo do arquivo.
- `ferramentas/prompt-claude-code.md`: briefing de identidade visual.

Para mudar algo: edite `ferramentas/gerar_site.py` (ou `public/style.css`) e rode `python3 ferramentas/gerar_site.py`.
Cada push na `main` publica sozinho no GitHub Pages (workflow em `.github/workflows/pages.yml`).

Ao registrar um domínio próprio, troque `DOMINIO` no gerador, rode de novo e faça o push.
