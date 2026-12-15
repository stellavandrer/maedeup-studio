/* The Maedeup Studio · interactions */
(() => {
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const LANG = document.documentElement.lang || 'fr';
  const L_ALL = {
    fr: { enter: 'Indiquez votre date', today: "C'est aujourd'hui… ou c'est passé", locale: 'fr-FR', day: 'Jour J', pre: 'J-', you: 'vous deux', menu: 'Menu', close: 'Fermer le menu', when: t => `avant le ${t}` },
    en: { enter: 'Enter your date', today: "It's today… or it has passed", locale: 'en-GB', day: 'Big Day', pre: 'D-', you: 'you two', menu: 'Menu', close: 'Close menu', when: t => `before ${t}` },
    ko: { enter: '날짜를 입력하세요', today: '오늘이거나 이미 지난 날짜예요', locale: 'ko-KR', day: '그날', pre: 'D-', you: '두 분', menu: '메뉴', close: '메뉴 닫기', when: t => `${t}까지` },
  };
  const L = L_ALL[LANG] || L_ALL.fr;

  /* Header : état au scroll */
  const hdr = $('.hdr');
  if (location.pathname.endsWith('contact.html')) document.body.classList.add('on-contact');
  let lastY = scrollY;
  const onScroll = () => {
    const y = scrollY;
    hdr && hdr.classList.toggle('scrolled', y > 40);
    if (hdr && Math.abs(y - lastY) > 6) { hdr.classList.toggle('hide', y > lastY && y > innerHeight * .8); lastY = y; }
    document.body.classList.toggle('past-hero', scrollY > innerHeight * .6);
    document.body.classList.toggle('past-fold', scrollY > innerHeight * 1.2);
  };
  addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* Menu mobile */
  const burger = $('.burger');
  if (burger) {
    const mnav = $('#mnav'), ph = $('.mnav-ph img');
    const isOpen = () => document.body.classList.contains('menu-open');
    const toggle = (open) => {
      if (open === isOpen()) return;
      document.body.classList.toggle('menu-open', open);
      burger.setAttribute('aria-expanded', open);
      burger.setAttribute('aria-label', open ? L.close : L.menu);
      document.body.style.overflow = open ? 'hidden' : '';
      if (mnav) mnav.inert = !open;
      if (open) setTimeout(() => { const f = $('.mnav-links a'); f && f.focus({ preventScroll: true }); }, 350);
      else burger.focus({ preventScroll: true });
    };
    burger.addEventListener('click', () => toggle(!isOpen()));
    $$('.mnav a').forEach(a => a.addEventListener('click', () => toggle(false)));
    addEventListener('keydown', e => e.key === 'Escape' && toggle(false));
    /* L'image d'aperçu suit le lien survolé */
    if (ph) $$('.mnav-links a').forEach(a => ['mouseenter', 'focus'].forEach(ev => a.addEventListener(ev, () => {
      if (ph.getAttribute('src') === a.dataset.img) return;
      ph.style.opacity = 0;
      setTimeout(() => { ph.src = a.dataset.img; ph.style.opacity = 1; }, 180);
    })));
    /* Garder le focus dans le menu ouvert (burger + liens) */
    addEventListener('keydown', e => {
      if (e.key !== 'Tab' || !isOpen()) return;
      const f = [burger, ...$$('a', mnav)], i = f.indexOf(document.activeElement);
      if (e.shiftKey && i <= 0) { e.preventDefault(); f[f.length - 1].focus(); }
      else if (!e.shiftKey && i === f.length - 1) { e.preventDefault(); f[0].focus(); }
    });
    matchMedia('(min-width: 1024px)').addEventListener('change', m => m.matches && toggle(false));
  }

  /* Apparitions */
  /* Un élément masqué (clip-path 100 %) n'est jamais « visible » pour l'observer :
     on observe son parent et on révèle l'élément masqué. */
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return;
    (e.target._reveal || e.target).classList.add('in');
    io.unobserve(e.target);
  }), { threshold: .12, rootMargin: '0px 0px -40px 0px' });
  $$('.rv').forEach(el => io.observe(el));
  $$('.mask-in').forEach(el => { const p = el.parentElement; p._reveal = el; io.observe(p); });
  /* Filet de sécurité : tout ce qui est dans le premier écran apparaît quoi qu'il arrive */
  setTimeout(() => $$('.rv:not(.in), .mask-in:not(.in)').forEach(el => {
    if (el.parentElement.getBoundingClientRect().top < innerHeight) el.classList.add('in');
  }), 1200);

  /* Moving portraits : chaque vignette joue son plan du film (data-start / data-end) */
  const FILM = 'assets/video/film-nb.mp4';
  const canHover = matchMedia('(hover: hover)').matches;
  $$('.mp[data-start]').forEach(card => {
    const start = parseFloat(card.dataset.start), end = parseFloat(card.dataset.end);
    let v;
    const ensure = () => {
      if (v) return v;
      v = document.createElement('video');
      v.muted = true; v.playsInline = true; v.preload = 'auto';
      v.setAttribute('aria-hidden', 'true');
      v.src = `${FILM}#t=${start},${end}`;
      v.addEventListener('timeupdate', () => { if (v.currentTime >= end - .05) v.currentTime = start; });
      card.prepend(v);
      return v;
    };
    const play = () => {
      if (reduce) return;
      const vid = ensure();
      if (Math.abs(vid.currentTime - start) > (end - start)) vid.currentTime = start;
      vid.play().then(() => card.classList.add('playing')).catch(() => {});
    };
    const stop = () => { if (v) { v.pause(); card.classList.remove('playing'); } };
    if (canHover) {
      card.addEventListener('mouseenter', play);
      card.addEventListener('mouseleave', stop);
      card.addEventListener('focus', play);
      card.addEventListener('blur', stop);
    }
    /* tactile : on garde les images fixes (plus léger qu'une dizaine de vidéos simultanées) */
  });

  /* Lightbox film complet */
  const lb = $('.lb');
  if (lb) {
    const lv = $('video', lb), ttl = $('.ttl', lb);
    let last;
    const open = (t, start) => {
      last = document.activeElement;
      ttl.textContent = t || 'The Maedeup Studio';
      lv.currentTime = start || 0;
      lb.classList.add('open'); lb.setAttribute('aria-hidden', 'false');
      document.body.style.overflow = 'hidden';
      lv.play().catch(() => {});
      $('.x', lb).focus();
    };
    const close = () => {
      lb.classList.remove('open'); lb.setAttribute('aria-hidden', 'true');
      document.body.style.overflow = ''; lv.pause(); last && last.focus();
    };
    $$('[data-lightbox]').forEach(a => a.addEventListener('click', e => {
      e.preventDefault(); open(a.dataset.title, parseFloat(a.dataset.start || 0));
    }));
    $('.x', lb).addEventListener('click', close);
    lb.addEventListener('click', e => e.target === lb && close());
    addEventListener('keydown', e => e.key === 'Escape' && lb.classList.contains('open') && close());
  }

  /* Retour en haut */
  const top = $('.totop');
  if (top) top.addEventListener('click', () => {
    window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' });
  });

  /* Carrousel d'avis : flèches + clavier */
  const rvList = $('.reviews');
  if (rvList) {
    const go = d => {
      const items = $$('li', rvList), x = rvList.scrollLeft;
      const i = items.findIndex(li => li.offsetLeft - rvList.offsetLeft >= x - 4);
      const t = items[Math.min(items.length - 1, Math.max(0, (i < 0 ? 0 : i) + d))];
      rvList.scrollTo({ left: t.offsetLeft - rvList.offsetLeft, behavior: reduce ? 'auto' : 'smooth' });
    };
    $$('.arrows button').forEach(b => b.addEventListener('click', () => go(+b.dataset.dir)));
    rvList.addEventListener('keydown', e => {
      if (e.key === 'ArrowRight') { e.preventDefault(); go(1); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); go(-1); }
    });
  }

  /* Filtres histoires */
  const filters = $('.filters');
  if (filters) {
    filters.addEventListener('click', e => {
      const b = e.target.closest('button'); if (!b) return;
      $$('button', filters).forEach(x => x.setAttribute('aria-pressed', x === b));
      const f = b.dataset.f;
      $$('.stories .mp').forEach(c => c.classList.toggle('hide', f !== 'all' && !c.dataset.cat.includes(f)));
    });
  }

  /* Compte à rebours Jour J */
  const date = $('#date'), out = $('#jcount'), lbl = $('#jlabel');
  if (date && out) {
    const today = new Date(); today.setHours(0, 0, 0, 0);
    const iso = d => d.toISOString().slice(0, 10);
    date.min = iso(new Date(today.getTime() + 86400000));
    const upd = () => {
      if (!date.value) { out.innerHTML = `${L.pre}<em>?</em>`; lbl.textContent = L.enter; return; }
      const d = new Date(date.value + 'T00:00:00');
      const n = Math.round((d - today) / 86400000);
      if (n <= 0) { out.innerHTML = `<em>${L.day}</em>`; lbl.textContent = L.today; return; }
      out.innerHTML = `${L.pre}${n}`;
      const txt = d.toLocaleDateString(L.locale, { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' });
      lbl.textContent = L.when(txt);
    };
    date.addEventListener('input', upd); upd();
  }

  /* Formulaire (démo : pas d'envoi réel) */
  const form = $('#booking');
  if (form) {
    form.addEventListener('submit', e => {
      e.preventDefault();
      if (!form.reportValidity()) return;
      const name = (form.elements.prenoms.value || '').trim();
      $('#ok-name').textContent = name || L.you;
      form.hidden = true;
      const ok = $('.form-ok'); ok.classList.add('show'); ok.focus();
    });
  }

  /* Année footer */
  $$('[data-year]').forEach(el => el.textContent = new Date().getFullYear());
})();
