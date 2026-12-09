/* PT Panatek Mulya Sejahtera: motion (GSAP 3 + ScrollTrigger)
   - Elements enter and leave with direction: scrolling down they rise in from below and lift away at the top,
     scrolling up they drop in from above and sink away at the bottom.
   - Cards lift on hover; card photos zoom slowly.
   - Hero and large photos drift a little with scroll (parallax).
   Runs only when GSAP is loaded and reduced motion is not requested; otherwise everything stays visible and still. */
(() => {
  const root = document.documentElement;
  const { gsap, ScrollTrigger } = window;
  if (!gsap || !ScrollTrigger || !root.classList.contains('motion')) { root.classList.remove('motion'); return; }
  gsap.registerPlugin(ScrollTrigger);

  /* One motion vocabulary for the whole site */
  const EASE_IN = 'power3.out';   // entering: quick start, soft landing
  const EASE_OUT = 'power2.in';   // leaving: gentle start, quick exit
  const KINDS = {
    text:  { y: 28, dur: 0.9, stagger: 0.08 },
    card:  { y: 44, dur: 1.0, stagger: 0.1 },
    item:  { y: 20, dur: 0.8, stagger: 0.06 },
    media: { y: 36, dur: 1.1, stagger: 0.1, scale: 0.97 },
  };
  const START = 'top 88%';
  const END = 'bottom 8%';

  /* What moves, finest first: a target never sits inside another target */
  const CARDS = '.div-card, .product-card, .post-card, .bento__card, .vm-card, .ka-card, .info-card, .sc-card, .model-card, .social-item, .brand-type, .gallery__item';
  const ITEMS = '.trust__item, .logo-row > li, .milestone, .guide__row, .faq-item, .figures > div, .city-list > li, .dealer-list > li, .intro__facts > div, .footer__intro, .footer__col';
  const TEXT_GROUPS = '.head-center, .split-head, .faq__head, .spec-layout__head, .location__body, .partner__body, .penawaran__inner, .intro__body, .feature-split__body, .two-col > div:not(.two-col__aside), .dealer-band__grid, .form-panel__intro, .filter-bar';
  const MEDIA = '.intro__media, .feature-split__media, .partner__media, .location__map, .dealer__well, .spec-table-wrap, .two-col__aside, .model-empty, .form-panel__grid > :not(.form-panel__intro)';
  const SKIP = '.hero, .page-hero, .product-hero, .article__grid';

  const targets = new Map();
  const taken = (el) => [...targets.keys()].some((t) => t.contains(el) || el.contains(t));
  const add = (el, kind) => { if (!el.closest(SKIP) && !taken(el)) targets.set(el, kind); };
  document.querySelectorAll(CARDS).forEach((el) => add(el, 'card'));
  document.querySelectorAll(ITEMS).forEach((el) => add(el, 'item'));
  document.querySelectorAll(TEXT_GROUPS).forEach((g) => [...g.children].forEach((el) => add(el, 'text')));
  document.querySelectorAll(MEDIA).forEach((el) => add(el, 'media'));
  /* Anything still marked for reveal moves as one block; wrappers of targets simply show */
  document.querySelectorAll('[data-reveal]').forEach((el) => { if (!targets.has(el) && ![...targets.keys()].some((t) => el.contains(t))) add(el, 'text'); });
  document.querySelectorAll('[data-reveal]').forEach((el) => { if (!targets.has(el)) gsap.set(el, { opacity: 1 }); });

  /* Opacity only, never visibility: text stays findable and focusable while it waits */
  const show = (els, dir, k) => {
    els.forEach((el) => { if (gsap.getProperty(el, 'opacity') < 0.05) gsap.set(el, { y: dir * k.y, scale: k.scale || 1 }); });
    gsap.to(els, { opacity: 1, y: 0, scale: 1, duration: k.dur, ease: EASE_IN, stagger: k.stagger, overwrite: true });
  };
  const hide = (els, dir, k) => gsap.to(els, { opacity: 0, y: -dir * k.y * 0.6, duration: 0.5, ease: EASE_OUT, stagger: k.stagger * 0.5, overwrite: true });

  /* Build per kind, top to bottom so refresh order matches the page */
  Object.entries(KINDS).forEach(([kind, k]) => {
    const els = [...targets].filter(([, v]) => v === kind).map(([el]) => el);
    if (!els.length) return;
    gsap.set(els, { opacity: 0 });
    ScrollTrigger.batch(els, {
      start: START,
      end: END,
      interval: 0.1,
      onEnter: (b) => show(b, 1, k),
      onLeave: (b) => hide(b, 1, k),
      onEnterBack: (b) => show(b, -1, k),
      onLeaveBack: (b) => hide(b, -1, k),
    });
  });

  /* A keyboard user tabbing into something not yet shown sees it at once */
  document.addEventListener('focusin', (e) => {
    const t = [...targets.keys()].find((el) => el.contains(e.target));
    if (t && gsap.getProperty(t, 'opacity') < 1) gsap.to(t, { opacity: 1, y: 0, scale: 1, duration: 0.3, ease: EASE_IN, overwrite: true });
  });

  /* Page openers: run once on load */
  const pageHero = document.querySelector('.page-hero');
  if (pageHero) {
    const tl = gsap.timeline({ defaults: { ease: EASE_IN } });
    tl.from('.page-hero__media', { scale: 1.08, duration: 1.8, ease: 'power2.out' }, 0)
      .fromTo('.page-hero__inner > *', { opacity: 0, y: 28 }, { opacity: 1, y: 0, duration: 1, stagger: 0.1 }, 0.15);
    /* Photo drifts down as the hero scrolls away */
    gsap.to('.page-hero__media', { yPercent: 14, ease: 'none', scrollTrigger: { trigger: pageHero, start: 'top top', end: 'bottom top', scrub: true } });
  }
  const productHero = document.querySelector('.product-hero');
  if (productHero) {
    gsap.timeline({ defaults: { ease: EASE_IN } })
      .fromTo('.product-hero__body > *', { opacity: 0, y: 28 }, { opacity: 1, y: 0, duration: 1, stagger: 0.08 }, 0.1)
      .fromTo('.product-hero__media', { opacity: 0, y: 36, scale: 0.96 }, { opacity: 1, y: 0, scale: 1, duration: 1.2 }, 0.2);
  }
  /* Homepage slider: slides drift as the hero scrolls away (the slider runs its own crossfade) */
  const homeHero = document.querySelector('.hero');
  if (homeHero) {
    gsap.to('.hero__slides', { yPercent: 12, ease: 'none', scrollTrigger: { trigger: homeHero, start: 'top top', end: 'bottom top', scrub: true } });
  }

  /* Large photos: a slow parallax inside their frame */
  document.querySelectorAll('.penawaran__media > img, .partner__media > img, .intro__media > img, .feature-split__media > img').forEach((img) => {
    gsap.fromTo(img, { yPercent: -5, scale: 1.14 }, {
      yPercent: 5, scale: 1.14, ease: 'none',
      scrollTrigger: { trigger: img.parentElement, start: 'top bottom', end: 'bottom top', scrub: 0.6 },
    });
  });

  /* Card hover: lift, and the photo inside zooms slowly; pointer devices only */
  if (matchMedia('(hover: hover) and (pointer: fine)').matches) {
    document.querySelectorAll(`${CARDS}, .logo-cell`).forEach((card) => {
      const img = card.querySelector('.div-card__media > img, .product-card__media > img, .post-card__media > img, .bento__card > img, .bento__media > img, .gallery__media > img');
      const lift = card.matches('.logo-cell, .brand-type, .gallery__item') ? -4 : -6;
      card.addEventListener('pointerenter', () => {
        gsap.to(card, { y: lift, duration: 0.45, ease: EASE_IN, overwrite: 'auto' });
        if (img) gsap.to(img, { scale: 1.06, duration: 1.1, ease: 'power2.out', overwrite: 'auto' });
      });
      card.addEventListener('pointerleave', () => {
        gsap.to(card, { y: 0, duration: 0.6, ease: EASE_IN, overwrite: 'auto' });
        if (img) gsap.to(img, { scale: 1, duration: 0.9, ease: 'power2.out', overwrite: 'auto' });
      });
    });
  }

  /* Layout changes that move later sections: recalculate trigger positions */
  let pending = 0;
  const refresh = () => { cancelAnimationFrame(pending); pending = requestAnimationFrame(() => ScrollTrigger.refresh()); };
  document.querySelectorAll('details').forEach((d) => d.addEventListener('toggle', refresh));
  document.addEventListener('panatek:filter', () => {
    /* Newly shown filter results appear at once, then positions update */
    document.querySelectorAll('[data-filter-item]:not([hidden])').forEach((el) => gsap.to(el, { opacity: 1, y: 0, scale: 1, duration: 0.5, ease: EASE_IN, overwrite: true }));
    refresh();
  });
  window.addEventListener('load', refresh);
})();
