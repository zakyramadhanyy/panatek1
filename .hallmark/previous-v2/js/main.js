/* PT Panatek Mulya Sejahtera: homepage interactions */

/* KONFIGURASI: isi nomor WhatsApp resmi dengan format internasional tanpa "+" atau spasi, contoh: "6281234567890".
   Selama kosong, semua tombol WhatsApp mengarah ke formulir penawaran dan formulir tidak mengirim apa pun. */
const PANATEK = {
  whatsapp: '',
  pesanAwal: 'Halo Panatek, saya ingin bertanya tentang produk.',
};

const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;
const waNumber = PANATEK.whatsapp.replace(/\D/g, '');
const waLink = (text) => `https://wa.me/${waNumber}?text=${encodeURIComponent(text)}`;

/* WhatsApp links: live only when a number is configured */
if (waNumber) {
  document.querySelectorAll('[data-wa]').forEach((a) => {
    a.href = waLink(PANATEK.pesanAwal);
    a.target = '_blank';
    a.rel = 'noopener';
  });
}

/* Placeholder audit mode: open the page with ?placeholder to outline every sample block */
if (new URLSearchParams(location.search).has('placeholder')) document.documentElement.classList.add('show-placeholders');

/* Header shadow once the page scrolls */
const header = document.querySelector('[data-header]');
let ticking = false;
const syncHeader = () => { header.classList.toggle('is-scrolled', window.scrollY > 8); ticking = false; };
window.addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(syncHeader); } }, { passive: true });
syncHeader();

/* Produk dropdown */
const nav = document.querySelector('[data-nav]');
const dropBtn = document.querySelector('[data-drop]');
const closeDrop = () => dropBtn.setAttribute('aria-expanded', 'false');
dropBtn.addEventListener('click', () => dropBtn.setAttribute('aria-expanded', String(dropBtn.getAttribute('aria-expanded') !== 'true')));

/* Mobile menu */
const navToggle = document.querySelector('[data-nav-toggle]');
const setMenu = (open) => {
  nav.classList.toggle('is-open', open);
  navToggle.setAttribute('aria-expanded', String(open));
  navToggle.setAttribute('aria-label', open ? 'Tutup menu' : 'Buka menu');
};
navToggle.addEventListener('click', () => setMenu(!nav.classList.contains('is-open')));
nav.querySelectorAll('.nav__links a').forEach((a) => a.addEventListener('click', () => { setMenu(false); closeDrop(); }));

document.addEventListener('click', (e) => {
  if (!e.target.closest('.nav__drop')) closeDrop();
  if (!e.target.closest('[data-nav]')) setMenu(false);
});
document.addEventListener('keydown', (e) => {
  if (e.key !== 'Escape') return;
  if (dropBtn.getAttribute('aria-expanded') === 'true') { closeDrop(); dropBtn.focus(); }
  if (nav.classList.contains('is-open')) { setMenu(false); navToggle.focus(); }
});

/* Product rail */
const rail = document.querySelector('[data-rail]');
const prev = document.querySelector('[data-rail-prev]');
const next = document.querySelector('[data-rail-next]');
if (rail && prev && next) {
  const step = () => {
    const card = rail.querySelector('li');
    const gap = parseFloat(getComputedStyle(rail).columnGap) || 0;
    return card ? card.getBoundingClientRect().width + gap : rail.clientWidth * 0.8;
  };
  const syncRail = () => {
    const max = rail.scrollWidth - rail.clientWidth - 2;
    prev.disabled = rail.scrollLeft <= 2;
    next.disabled = rail.scrollLeft >= max;
  };
  prev.addEventListener('click', () => rail.scrollBy({ left: -step(), behavior: reduceMotion ? 'auto' : 'smooth' }));
  next.addEventListener('click', () => rail.scrollBy({ left: step(), behavior: reduceMotion ? 'auto' : 'smooth' }));
  rail.addEventListener('scroll', () => requestAnimationFrame(syncRail), { passive: true });
  window.addEventListener('resize', syncRail);
  syncRail();
}

/* "Tanya Harga" picks the product in the quotation form */
const form = document.querySelector('#form-penawaran');
const produkSelect = document.querySelector('#f-produk');
document.querySelectorAll('[data-produk]').forEach((a) => {
  a.addEventListener('click', () => {
    produkSelect.value = a.dataset.produk;
    produkSelect.removeAttribute('aria-invalid');
    setTimeout(() => document.querySelector('#f-nama').focus({ preventScroll: true }), reduceMotion ? 0 : 600);
  });
});

/* Quotation form: validates, then opens WhatsApp with the request written out */
if (form) {
  const status = form.querySelector('#form-status');
  const say = (text, isError) => { status.textContent = text; status.classList.toggle('is-error', Boolean(isError)); };
  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const fields = [...form.querySelectorAll('input, select')];
    let firstBad = null;
    fields.forEach((f) => {
      const ok = f.checkValidity() && (!f.required || f.value.trim() !== '');
      f.setAttribute('aria-invalid', ok ? 'false' : 'true');
      if (!ok) { f.setAttribute('aria-describedby', 'form-status'); if (!firstBad) firstBad = f; } else f.removeAttribute('aria-describedby');
    });
    if (firstBad) { say('Lengkapi nama, produk, jumlah, dan kota tujuan agar penawaran bisa disiapkan.', true); firstBad.focus(); return; }

    const d = Object.fromEntries(new FormData(form));
    const text = [
      'Halo Panatek, saya ingin meminta penawaran.',
      `Nama: ${d.nama.trim()}`,
      d.perusahaan.trim() ? `Perusahaan: ${d.perusahaan.trim()}` : '',
      `Produk: ${d.produk}`,
      `Jumlah: ${d.jumlah.trim()}`,
      `Kota tujuan: ${d.kota.trim()}`,
    ].filter(Boolean).join('\n');

    if (!waNumber) { say('Formulir ini belum tersambung: nomor WhatsApp Panatek belum diatur, jadi permintaan belum terkirim.', true); return; }
    window.open(waLink(text), '_blank', 'noopener');
    say('WhatsApp dibuka di tab baru dengan pesan terisi. Tekan kirim di sana untuk meneruskan permintaan.');
  });
  form.addEventListener('input', (e) => { if (e.target.getAttribute('aria-invalid') === 'true' && e.target.value.trim()) e.target.setAttribute('aria-invalid', 'false'); });
}

/* One reveal, once */
const revealIO = new IntersectionObserver((entries) => entries.forEach((en) => {
  if (en.isIntersecting) { en.target.classList.add('is-in'); revealIO.unobserve(en.target); }
}), { rootMargin: '0px 0px -10% 0px' });
document.querySelectorAll('[data-reveal]').forEach((el) => revealIO.observe(el));

/* Floating WhatsApp: shows after the hero, steps aside at the quotation form and footer */
const waFloat = document.querySelector('[data-wa-float]');
if (waFloat) {
  const state = { hero: true, end: false };
  const sync = () => waFloat.classList.toggle('is-visible', !state.hero && !state.end);
  new IntersectionObserver(([en]) => { state.hero = en.isIntersecting; sync(); }).observe(document.querySelector('[data-hero]'));
  const ends = new Set();
  const endIO = new IntersectionObserver((entries) => {
    entries.forEach((en) => (en.isIntersecting ? ends.add(en.target) : ends.delete(en.target)));
    state.end = ends.size > 0; sync();
  });
  ['#penawaran', '.site-footer'].forEach((s) => { const el = document.querySelector(s); if (el) endIO.observe(el); });
}
