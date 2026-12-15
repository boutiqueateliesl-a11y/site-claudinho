{
  // Número do WhatsApp vem do atributo data-wa do <body> (só dígitos, com 55 e DDD)
  const wa = document.body.dataset.wa;
  const f = document.getElementById('orc');
  if (f) f.addEventListener('submit', e => {
    e.preventDefault();
    const v = id => (document.getElementById(id)?.value || '').trim();
    const msg = 'Olá, Claudinho! Quero um orçamento.\n' +
      'Nome: ' + v('o-nome') + '\n' +
      'Bairro: ' + v('o-bairro') + '\n' +
      'Serviço: ' + v('o-servico') + '\n' +
      (v('o-desc') ? 'Detalhes: ' + v('o-desc') + '\n' : '') +
      'Vou mandar uma foto aqui também.';
    const url = 'https://wa.me/' + wa + '?text=' + encodeURIComponent(msg);
    if (typeof gtag === 'function') gtag('event', 'generate_lead', {method: 'whatsapp_form'});
    window.location.href = url;
  });
  // Conversão: clique em qualquer link do WhatsApp (para Google Ads / GA4)
  document.addEventListener('click', e => {
    const a = e.target.closest('a[href*="wa.me"]');
    if (a && typeof gtag === 'function') gtag('event', 'contact_whatsapp', {link_url: a.href});
  });
  const y = document.getElementById('ano');
  if (y) y.textContent = new Date().getFullYear();

  // Player antes e depois
  const pl = document.querySelector('.player');
  if (pl) {
    const cs = [...pl.querySelectorAll('.cena')], ps = [...pl.querySelectorAll('.ponto')];
    const calmo = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    let i = 0, t = null;
    const marca = n => ps.forEach((p, k) => p.classList.toggle('on', k === n));
    const ir = n => {
      if (n === i) return;
      const a = cs[i], b = cs[n];
      b.style.transition = 'none'; b.classList.remove('feito', 'sai'); b.offsetWidth; b.style.transition = '';
      a.classList.remove('atual'); a.classList.add('sai'); b.classList.add('atual');
      setTimeout(() => { a.style.transition = 'none'; a.classList.remove('sai', 'feito'); a.offsetWidth; a.style.transition = ''; }, 950);
      i = n; marca(n);
      if (calmo) b.classList.add('feito');
    };
    const passo = () => {
      const c = cs[i];
      if (!c.classList.contains('fim') && !c.classList.contains('feito')) { c.classList.add('feito'); t = setTimeout(passo, 2600); }
      else { ir((i + 1) % cs.length); t = setTimeout(passo, cs[i].classList.contains('fim') ? 3400 : 1900); }
    };
    const toca = d => { clearTimeout(t); if (!calmo) t = setTimeout(passo, d); };
    ps.forEach((p, k) => p.addEventListener('click', () => { ir(k); toca(1900); }));
    document.addEventListener('visibilitychange', () => document.hidden ? clearTimeout(t) : toca(1200));
    if (calmo) cs.forEach(c => c.classList.add('feito')); else toca(1900);
  }
}
