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

  // Bloco de notas: 2 folhas de 5 tarefas; risca uma a uma, carimba e vira a folha
  const bl = document.querySelector('.bloco');
  if (bl) {
    const fs = [...bl.querySelectorAll('.folha')];
    const calmo = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    let f = 0, k = 0, t = null;
    const limpa = el => { el.classList.add('zera'); el.classList.remove('vira', 'pronto', 'cima'); el.querySelectorAll('li').forEach(l => l.classList.remove('feito')); el.offsetWidth; el.classList.remove('zera'); };
    const tick = () => {
      const fo = fs[f], it = fo.querySelectorAll('li');
      if (k < it.length) { it[k++].classList.add('feito'); t = setTimeout(tick, 850); }
      else if (!fo.classList.contains('pronto')) { fo.classList.add('pronto'); t = setTimeout(tick, 2200); }
      else {
        const prox = (f + 1) % fs.length;
        fs[prox].style.zIndex = 1; fo.classList.add('vira');
        setTimeout(() => { limpa(fo); fo.style.zIndex = 0; fs[prox].classList.add('cima'); fs[prox].style.zIndex = ''; fo.style.zIndex = ''; }, 700);
        f = prox; k = 0; t = setTimeout(tick, 1300);
      }
    };
    if (calmo) { fs[0].querySelectorAll('li').forEach(l => l.classList.add('feito')); fs[0].classList.add('pronto'); }
    else {
      t = setTimeout(tick, 900);
      document.addEventListener('visibilitychange', () => { clearTimeout(t); if (!document.hidden) t = setTimeout(tick, 900); });
    }
  }
}
