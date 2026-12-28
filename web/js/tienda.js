// Comportamiento compartido del catálogo y las fichas de IPAL
{
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // aparición al hacer scroll
  const items = document.querySelectorAll('.rv,.ri');
  if ('IntersectionObserver' in window && !reduce) {
    const io = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
    }), { rootMargin: '0px 0px -8% 0px', threshold: .08 });
    items.forEach(el => io.observe(el));
  } else items.forEach(el => el.classList.add('in'));

  // cabecera: fondo al bajar y se esconde al seguir bajando
  const header = document.getElementById('top');
  let lastY = scrollY, ticking = false;
  const onScroll = () => {
    const y = scrollY;
    header.classList.toggle('solid', y > 30);
    header.classList.toggle('hide', y > 400 && y > lastY + 2);
    lastY = y; ticking = false;
  };
  addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  onScroll();

  // galería de la ficha: cambiar foto grande
  const big = document.getElementById('big');
  document.querySelectorAll('.thumbs button').forEach(b => b.addEventListener('click', () => {
    big.src = b.dataset.src; big.alt = b.dataset.alt;
    document.querySelectorAll('.thumbs button').forEach(x => x.setAttribute('aria-pressed', x === b));
  }));

  // botón "Pide el tuyo": copia el mensaje y abre el chat de Instagram
  const toast = document.getElementById('toast');
  const order = document.getElementById('order');
  if (order) order.addEventListener('click', () => {
    const msg = order.dataset.msg;
    try { navigator.clipboard.writeText(msg).catch(() => {}); } catch (e) {}
    if (toast) {
      toast.textContent = 'Mensaje copiado: «' + msg + '». Si no aparece escrito, pégalo en el chat.';
      toast.classList.add('on');
      setTimeout(() => toast.classList.remove('on'), 6000);
    }
  });

  // menú móvil
  {
    const hd = document.getElementById('top'), bg = document.getElementById('burger'), menu = document.getElementById('menu');
    const setMenu = open => { hd.classList.toggle('menu-open', open); bg.setAttribute('aria-expanded', open); bg.setAttribute('aria-label', open ? 'Cerrar menú' : 'Abrir menú'); };
    bg.addEventListener('click', () => setMenu(!hd.classList.contains('menu-open')));
    menu.querySelectorAll('a').forEach(a => a.addEventListener('click', () => setMenu(false)));
    addEventListener('keydown', e => { if (e.key === 'Escape') setMenu(false); });
    document.addEventListener('click', e => { if (!hd.contains(e.target)) setMenu(false); });
  }
}
