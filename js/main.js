/* PT Panatek Mulya Sejahtera: homepage interactions */

/* KONFIGURASI: isi nomor WhatsApp resmi dengan format internasional tanpa "+" atau spasi, contoh: "6281234567890".
   Selama kosong, tombol WhatsApp mengarah ke section CTA penawaran atau halaman Kontak, dan "Tanya Harga" mengarah ke formulir di halaman Kontak. */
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

/* Swipe rails (phones): each [data-rail] list has its own prev/next arrows inside the same container */
document.querySelectorAll('[data-rail]').forEach((rail) => {
  const scope = rail.closest('.container') || document;
  const prev = scope.querySelector('[data-rail-prev]');
  const next = scope.querySelector('[data-rail-next]');
  if (!prev || !next) return;
  const step = () => {
    const card = rail.firstElementChild;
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
});

/* "Tanya Harga": with a WhatsApp number set, opens WhatsApp asking about that product;
   otherwise the link goes to the quotation form on the Kontak page with the product preselected */
if (waNumber) {
  document.querySelectorAll('[data-produk]').forEach((a) => {
    a.href = waLink(`Halo Panatek, saya ingin menanyakan harga ${a.dataset.produk}.`);
    a.target = '_blank';
    a.rel = 'noopener';
  });
}

/* Scroll reveals, card hover and parallax live in js/motion.js (GSAP + ScrollTrigger) */

/* Floating WhatsApp: shows after the hero, steps aside at the quotation CTA and footer */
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
  ['#penawaran', '#form-penawaran', '.site-footer'].forEach((s) => { const el = document.querySelector(s); if (el) endIO.observe(el); });
}

/* Hero slider: crossfade, autoplay with pause, keyboard and touch, still under reduced motion */
const carousel = document.querySelector('[data-carousel]');
if (carousel) {
  const slides = [...carousel.querySelectorAll('[data-slide]')];
  const dots = [...carousel.querySelectorAll('[data-goto]')];
  const INTERVAL = 7000;
  carousel.style.setProperty('--hero-interval', `${INTERVAL}ms`);
  let index = 0, timer = null, started = 0, remaining = INTERVAL;
  const state = { user: reduceMotion, hover: false, focus: false, hidden: false, offscreen: false };
  if (reduceMotion) carousel.classList.add('is-static');

  const setFocusable = (slide, on) => slide.querySelectorAll('a, button').forEach((el) => (on ? el.removeAttribute('tabindex') : el.setAttribute('tabindex', '-1')));
  const show = (i) => {
    index = (i + slides.length) % slides.length;
    slides.forEach((s, n) => {
      const on = n === index;
      s.classList.toggle('is-active', on);
      on ? s.removeAttribute('aria-hidden') : s.setAttribute('aria-hidden', 'true');
      setFocusable(s, on);
      if (on) s.querySelectorAll('img[loading="lazy"]').forEach((img) => (img.loading = 'eager'));
    });
    dots.forEach((d, n) => (n === index ? d.setAttribute('aria-current', 'true') : d.removeAttribute('aria-current')));
    // restart the progress bar on the active dot
    const fill = dots[index]?.querySelector('.hero__dot-fill');
    if (fill) { fill.style.animation = 'none'; void fill.offsetWidth; fill.style.animation = ''; }
    remaining = INTERVAL;
    schedule();
  };
  const paused = () => state.user || state.hover || state.focus || state.hidden || state.offscreen;
  const schedule = () => {
    clearTimeout(timer);
    carousel.classList.toggle('is-paused', paused() && !reduceMotion);
    if (paused()) return;
    started = Date.now();
    timer = setTimeout(() => show(index + 1), remaining);
  };
  const hold = () => { if (timer && !paused()) remaining -= Date.now() - started; };
  const update = (key, value) => { if (!state[key] && value) hold(); state[key] = value; schedule(); };

  // choosing a slide by hand hands control to the visitor: autoplay stops for the rest of the visit
  const takeOver = () => { state.user = true; carousel.classList.add('is-static'); };
  carousel.querySelector('[data-next]').addEventListener('click', () => { takeOver(); show(index + 1); });
  carousel.querySelector('[data-prev]').addEventListener('click', () => { takeOver(); show(index - 1); });
  dots.forEach((d) => d.addEventListener('click', () => { takeOver(); show(Number(d.dataset.goto)); }));
  // the hero fills the screen, so hover pauses only over the words and the controls, not the whole photograph
  carousel.querySelectorAll('.hero__content, .hero__controls').forEach((zone) => {
    zone.addEventListener('pointerenter', (e) => { if (e.pointerType === 'mouse') update('hover', true); });
    zone.addEventListener('pointerleave', () => update('hover', false));
  });
  carousel.addEventListener('focusin', () => update('focus', true));
  carousel.addEventListener('focusout', (e) => { if (!carousel.contains(e.relatedTarget)) update('focus', false); });
  carousel.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowRight') { e.preventDefault(); takeOver(); show(index + 1); }
    if (e.key === 'ArrowLeft') { e.preventDefault(); takeOver(); show(index - 1); }
  });
  document.addEventListener('visibilitychange', () => update('hidden', document.hidden));
  new IntersectionObserver(([en]) => update('offscreen', !en.isIntersecting), { threshold: 0.2 }).observe(carousel);

  let x0 = null;
  carousel.addEventListener('touchstart', (e) => { x0 = e.touches[0].clientX; }, { passive: true });
  carousel.addEventListener('touchend', (e) => {
    if (x0 === null) return;
    const dx = e.changedTouches[0].clientX - x0; x0 = null;
    if (Math.abs(dx) > 48) { takeOver(); show(index + (dx < 0 ? 1 : -1)); }
  }, { passive: true });

  show(0);
}

/* Service-center map: Leaflet with OpenStreetMap tiles; every pin carries its city name; clicking a pin zooms to its city, clicking it again zooms back out */
const mapEl = document.querySelector('[data-map]');
const SERVICE_CITIES = [
  { city: 'Pekanbaru', lat: 0.5071, lng: 101.4478 },
  { city: 'Jakarta', lat: -6.2088, lng: 106.8456, side: 'top' },
  { city: 'Bandung', lat: -6.9175, lng: 107.6191, side: 'bottom' },
  { city: 'Surabaya', lat: -7.2575, lng: 112.7521, side: 'top' },
  { city: 'Bali', lat: -8.6705, lng: 115.2126 },
  { city: 'Makassar', lat: -5.1477, lng: 119.4327, side: 'left' },
];
function initMap() {
  const map = L.map(mapEl, { scrollWheelZoom: false, zoomSnap: 0.25, attributionControl: true, zoomControl: false });
  L.control.zoom({ position: 'bottomright' }).addTo(map);
  L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
    maxZoom: 18,
    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>',
  }).addTo(map);
  // the map only zooms with the wheel after a click, so it never traps page scroll
  map.on('click', () => map.scrollWheelZoom.enable());
  mapEl.addEventListener('mouseleave', () => map.scrollWheelZoom.disable());

  const offsets = { top: [0, -12], bottom: [0, 12], left: [-12, 0], right: [12, 0] };
  /* On a phone the map is small: labels sit on the side with free room, so no two names overlap */
  const compact = matchMedia('(max-width: 40rem)');
  const narrow = matchMedia('(max-width: 24rem)');
  const COMPACT_SIDE = narrow.matches
    ? { Pekanbaru: 'bottom', Jakarta: 'left', Bandung: 'bottom', Surabaya: 'top', Bali: 'bottom', Makassar: 'bottom' }
    : { Pekanbaru: 'right', Jakarta: 'left', Bandung: 'bottom', Surabaya: 'top', Bali: 'bottom', Makassar: 'top' };
  const points = mapEl.dataset.mapPoints ? JSON.parse(mapEl.dataset.mapPoints) : SERVICE_CITIES;
  const markers = points.map((c) => {
    const icon = L.divIcon({ className: 'sc-pin', html: '<span></span>', iconSize: [24, 24], iconAnchor: [12, 12] });
    const label = points === SERVICE_CITIES ? `Service center ${c.city}` : c.city;
    const marker = L.marker([c.lat, c.lng], { icon, title: label, alt: label, keyboard: true }).addTo(map);
    const dir = (compact.matches && points === SERVICE_CITIES && COMPACT_SIDE[c.city]) || c.side || 'right';
    marker.bindTooltip(c.city, { permanent: true, direction: dir, offset: offsets[dir], className: 'sc-label' });
    return marker;
  });
  const bounds = L.latLngBounds(markers.map((m) => m.getLatLng()));
  const fitAll = () => (points.length === 1
    ? map.setView(markers[0].getLatLng(), Number(mapEl.dataset.mapZoom) || 14)
    : map.fitBounds(bounds, { paddingTopLeft: [56, 56], paddingBottomRight: [56, 48] }));
  fitAll();

  let current = null;
  markers.forEach((m) => m.on('click', () => {
    const next = current === m ? null : m;
    markers.forEach((x) => {
      x.getElement()?.classList.toggle('is-active', x === next);
    });
    current = next;
    next ? map.flyTo(next.getLatLng(), 10, { duration: reduceMotion ? 0 : 0.9 }) : fitAll();
  }));
  mapEl.classList.add('is-ready');
  new ResizeObserver(() => map.invalidateSize()).observe(mapEl);
}

/* Leaflet (148 KB) and its stylesheet load only when the dealer section nears the screen */
if (mapEl) {
  const loadMap = () => {
    const css = document.createElement('link');
    css.rel = 'stylesheet'; css.href = '/assets/vendor/leaflet/leaflet.css';
    document.head.appendChild(css);
    const js = document.createElement('script');
    js.src = '/assets/vendor/leaflet/leaflet.js';
    js.onload = () => { if (window.L) initMap(); };
    document.head.appendChild(js);
  };
  const mapIO = new IntersectionObserver((entries) => {
    if (entries.some((e) => e.isIntersecting)) { mapIO.disconnect(); loadMap(); }
  }, { rootMargin: '600px 0px' });
  mapIO.observe(mapEl);
}


/* Filters (Produk, Artikel): chips and brand buttons filter one list; state lives in the URL (?kategori=, ?brand=) */
const scope = document.querySelector('[data-filter-scope]');
if (scope) {
  const items = [...document.querySelectorAll('[data-filter-item]')];
  const controls = [...document.querySelectorAll('[data-filter]')];
  const status = scope.querySelector('[data-filter-status]');
  const empty = scope.querySelector('[data-filter-empty]');
  const emptyText = empty?.querySelector('[data-empty-text]');
  const defaultEmpty = emptyText?.textContent;
  const noun = status?.dataset.noun || 'produk';
  const params = new URLSearchParams(location.search);
  const state = { kategori: params.get('kategori') || '', brand: params.get('brand') || '' };
  const apply = (scroll) => {
    let shown = 0;
    items.forEach((el) => {
      const okK = !state.kategori || (el.dataset.kategori || '').split(' ').includes(state.kategori);
      const okB = !state.brand || (el.dataset.brand || '').split(' ').includes(state.brand);
      el.hidden = !(okK && okB);
      if (!el.hidden) shown += 1;
    });
    controls.forEach((c) => c.setAttribute('aria-pressed', String((state[c.dataset.filter] || '') === c.dataset.value)));
    if (status) status.textContent = `Menampilkan ${shown} ${noun}`;
    if (empty) {
      empty.hidden = shown > 0;
      if (emptyText) emptyText.textContent = state.brand === 'yamato'
        ? 'Katalog YAMATO sedang disiapkan. Hubungi kami untuk informasi produk YAMATO.'
        : defaultEmpty;
    }
    const q = new URLSearchParams();
    if (state.kategori) q.set('kategori', state.kategori);
    if (state.brand) q.set('brand', state.brand);
    history.replaceState(null, '', `${location.pathname}${q.toString() ? `?${q}` : ''}${location.hash}`);
    document.dispatchEvent(new CustomEvent('panatek:filter'));
    if (scroll) scope.scrollIntoView({ behavior: reduceMotion ? 'auto' : 'smooth', block: 'start' });
  };
  controls.forEach((c) => c.addEventListener('click', () => {
    const key = c.dataset.filter;
    const value = state[key] === c.dataset.value && key === 'brand' ? '' : c.dataset.value;
    state[key] = value;
    if (key === 'kategori' && !value) state.brand = '';
    apply(!scope.contains(c));
  }));
  scope.querySelectorAll('[data-filter-reset]').forEach((b) => b.addEventListener('click', () => { state.kategori = ''; state.brand = ''; apply(false); }));
  apply(false);
}

/* Contact page: quotation form validates, then opens WhatsApp with the request written out; ?produk= preselects the product */
const quoteForm = document.querySelector('#quote-form');
if (quoteForm) {
  const statusEl = quoteForm.querySelector('#form-status');
  const say = (text, isError) => { statusEl.textContent = text; statusEl.classList.toggle('is-error', Boolean(isError)); };
  const produk = new URLSearchParams(location.search).get('produk');
  const select = quoteForm.querySelector('#f-produk');
  if (produk && select) {
    const match = [...select.options].find((o) => o.value.toLowerCase() === produk.toLowerCase());
    if (match) select.value = match.value;
    else { select.value = 'Lainnya'; quoteForm.querySelector('#f-catatan').value = produk; }
  }
  quoteForm.addEventListener('submit', (e) => {
    e.preventDefault();
    let firstBad = null;
    quoteForm.querySelectorAll('input, select, textarea').forEach((f) => {
      const ok = f.checkValidity() && (!f.required || f.value.trim() !== '');
      f.setAttribute('aria-invalid', ok ? 'false' : 'true');
      if (!ok) { f.setAttribute('aria-describedby', 'form-status'); if (!firstBad) firstBad = f; } else f.removeAttribute('aria-describedby');
    });
    if (firstBad) { say('Lengkapi nama, produk, jumlah, dan kota tujuan agar penawaran bisa disiapkan.', true); firstBad.focus(); return; }
    const d = Object.fromEntries(new FormData(quoteForm));
    const text = [
      'Halo Panatek, saya ingin meminta penawaran.',
      `Nama: ${d.nama.trim()}`,
      d.perusahaan.trim() ? `Perusahaan: ${d.perusahaan.trim()}` : '',
      `Produk: ${d.produk}`,
      `Jumlah: ${d.jumlah.trim()}`,
      `Kota tujuan: ${d.kota.trim()}`,
      d.catatan.trim() ? `Catatan: ${d.catatan.trim()}` : '',
    ].filter(Boolean).join('\n');
    if (!waNumber) { say('Formulir ini belum tersambung: nomor WhatsApp Panatek belum diatur, jadi permintaan belum terkirim.', true); return; }
    window.open(waLink(text), '_blank', 'noopener');
    say('WhatsApp dibuka di tab baru dengan pesan terisi. Tekan kirim di sana untuk meneruskan permintaan.');
  });
  quoteForm.addEventListener('input', (e) => { if (e.target.getAttribute('aria-invalid') === 'true' && e.target.value.trim()) e.target.setAttribute('aria-invalid', 'false'); });
}

/* Article table of contents: highlights the section being read; collapsed by default on small screens */
const toc = document.querySelector('[data-toc]');
if (toc) {
  if (matchMedia('(max-width: 60rem)').matches) toc.open = false;
  const links = [...toc.querySelectorAll('a[href^="#"]')];
  const targets = links.map((a) => document.querySelector(a.getAttribute('href'))).filter(Boolean);
  const tocIO = new IntersectionObserver((entries) => {
    entries.forEach((en) => {
      if (!en.isIntersecting) return;
      links.forEach((a) => a.classList.toggle('is-active', a.getAttribute('href') === `#${en.target.id}`));
    });
  }, { rootMargin: '-20% 0px -70% 0px' });
  targets.forEach((t) => tocIO.observe(t));
}
