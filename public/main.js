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
}
