// PT. Konstruksi Utama Indonesia — interactions

// Footer year
const yearEl = document.getElementById('year');
if (yearEl) yearEl.textContent = new Date().getFullYear();

// Nav: shadow on scroll
const nav = document.getElementById('nav');
if (nav) {
  const onScroll = () => nav.classList.toggle('scrolled', window.scrollY > 20);
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });
}

// Mobile menu
const toggle = document.getElementById('navToggle');
const links = document.querySelector('.nav__links');
if (toggle && links) {
  toggle.addEventListener('click', () => {
    const open = links.classList.toggle('open');
    toggle.setAttribute('aria-expanded', String(open));
    toggle.setAttribute('aria-label', open ? 'Tutup menu' : 'Buka menu');
  });
  links.addEventListener('click', (e) => {
    if (e.target.tagName === 'A') {
      links.classList.remove('open');
      toggle.setAttribute('aria-expanded', 'false');
    }
  });
}

// Scroll-reveal
const reveals = document.querySelectorAll('.reveal');
if ('IntersectionObserver' in window) {
  const io = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add('in');
        io.unobserve(entry.target);
      }
    });
  }, { threshold: 0.12, rootMargin: '0px 0px -8% 0px' });
  reveals.forEach((el) => io.observe(el));
} else {
  reveals.forEach((el) => el.classList.add('in'));
}

// WhatsApp FAB: open a picker with all team numbers.
// Without JS the FAB stays a direct link to the main number.
const waFab = document.getElementById('waFab');
const waMenu = document.getElementById('waMenu');
if (waFab && waMenu) {
  const setOpen = (open) => {
    waMenu.hidden = !open;
    waFab.setAttribute('aria-expanded', String(open));
    if (open) waMenu.querySelector('a')?.focus();
  };
  waFab.addEventListener('click', (e) => {
    e.preventDefault();
    setOpen(waMenu.hidden);
  });
  document.addEventListener('click', (e) => {
    if (!waMenu.hidden && !waMenu.contains(e.target) && !waFab.contains(e.target)) setOpen(false);
  });
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && !waMenu.hidden) { setOpen(false); waFab.focus(); }
  });
  waMenu.addEventListener('click', (e) => { if (e.target.closest('a')) setOpen(false); });
}
