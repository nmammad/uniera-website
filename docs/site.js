// UniEra site motion. Everything respects prefers-reduced-motion.
(() => {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const $ = (s, el = document) => el.querySelector(s), $$ = (s, el = document) => [...el.querySelectorAll(s)];

  // Scroll progress bar
  const bar = $('.progress');
  const onScroll = () => {
    const h = document.documentElement;
    if (bar) bar.style.transform = `scaleX(${h.scrollTop / Math.max(1, h.scrollHeight - h.clientHeight)})`;
    document.body.classList.toggle('scrolled', h.scrollTop > 10);
  };
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  // Reveal on scroll + count-up numbers
  const count = (el) => {
    const to = parseFloat(el.dataset.to); if (isNaN(to)) { el.textContent = el.dataset.to; return; }
    if (reduce) { el.textContent = to; return; }
    const t0 = performance.now(), dur = 1600;
    const step = (t) => { const p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 3);
      el.textContent = Math.round(to * e).toLocaleString(); if (p < 1) requestAnimationFrame(step); };
    requestAnimationFrame(step);
  };
  const io = new IntersectionObserver((es) => es.forEach((e) => {
    if (!e.isIntersecting) return;
    e.target.classList.add('in');
    $$('.count', e.target).forEach(count);
    io.unobserve(e.target);
  }), { threshold: 0.15 });
  $$('.reveal, .stat').forEach((el, i) => { el.style.transitionDelay = `${(i % 3) * 80}ms`; io.observe(el); });

  // Rotating university name in the hero
  const rot = $('.rotator');
  if (rot) {
    const words = $$('span', rot); let i = 0;
    words[0].classList.add('on');
    if (!reduce && words.length > 1) setInterval(() => {
      words[i].classList.remove('on'); words[i].classList.add('out');
      const prev = words[i]; setTimeout(() => prev.classList.remove('out'), 600);
      i = (i + 1) % words.length; words[i].classList.add('on');
    }, 2200);
  }

  // Live acceptance feed: newest slides in on top
  const feed = $('.feed');
  if (feed && !reduce) {
    setInterval(() => {
      const last = feed.lastElementChild; last.classList.add('enter');
      feed.prepend(last); requestAnimationFrame(() => requestAnimationFrame(() => last.classList.remove('enter')));
    }, 2600);
  }

  // Auto-playing stepper (click a step to jump)
  $$('.stepper').forEach((st) => {
    const items = $$('li', st), label = $('.stepper-count', st); let i = 0, timer;
    const show = (n) => {
      items.forEach((li, k) => { li.classList.toggle('on', k === n); li.classList.toggle('done', k < n); });
      if (label) label.textContent = `${st.dataset.step} ${n + 1} ${st.dataset.of} ${items.length}`;
    };
    const run = () => { clearInterval(timer); if (!reduce) timer = setInterval(() => { i = (i + 1) % items.length; show(i); }, 3800); };
    items.forEach((li, k) => li.addEventListener('click', () => { i = k; show(i); run(); }));
    show(0); run();
  });

  // Map: hover/tap a country to see its name
  const map = $('.mapwrap'), tip = map && $('.maptip', map);
  if (map) {
    $$('path.c', map).forEach((p) => {
      const show = (ev) => {
        const r = map.getBoundingClientRect(), pt = ev.touches ? ev.touches[0] : ev;
        tip.textContent = p.dataset.name; tip.style.left = `${pt.clientX - r.left}px`; tip.style.top = `${pt.clientY - r.top}px`;
        tip.classList.add('on');
      };
      p.addEventListener('mousemove', show); p.addEventListener('touchstart', show, { passive: true });
      p.addEventListener('mouseleave', () => tip.classList.remove('on'));
    });
  }

  // Subtle tilt on cards
  if (!reduce && matchMedia('(hover: hover)').matches) $$('.tilt').forEach((c) => {
    c.addEventListener('mousemove', (e) => { const r = c.getBoundingClientRect();
      const x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
      c.style.transform = `perspective(700px) rotateY(${x * 6}deg) rotateX(${-y * 6}deg) translateY(-4px)`; });
    c.addEventListener('mouseleave', () => { c.style.transform = ''; });
  });

  // Hero blobs follow the pointer a little
  const blobs = $$('.blob');
  if (!reduce && blobs.length) addEventListener('pointermove', (e) => {
    const x = e.clientX / innerWidth - .5, y = e.clientY / innerHeight - .5;
    blobs.forEach((b, k) => { b.style.transform = `translate(${x * (k ? -40 : 40)}px, ${y * (k ? -30 : 30)}px)`; });
  }, { passive: true });

  // Language menu
  const lb = $('.lang-btn');
  if (lb) {
    lb.addEventListener('click', (e) => { e.stopPropagation(); lb.parentElement.classList.toggle('open'); });
    addEventListener('click', () => lb.parentElement.classList.remove('open'));
  }

  // Contact form -> Web3Forms -> corporate@theuniera.com (mailto fallback if no key yet)
  const f = $('#contact');
  if (f) {
    const msg = $('#form-msg'), M = JSON.parse(f.dataset.msgs), key = f.dataset.key, email = f.dataset.email;
    f.addEventListener('submit', async (e) => {
      e.preventDefault(); msg.className = 'form-msg';
      if (!f.checkValidity() || !$('#agree').checked) { msg.textContent = M.f_missing; msg.className = 'form-msg err'; return; }
      const data = Object.fromEntries(new FormData(f));
      if (data.botcheck) return;
      const b = $('button', f); b.disabled = true; b.textContent = M.f_sending;
      try {
        let ok = false;
        if (key) {
          data.access_key = key; data.replyto = data.email;
          const r = await fetch('https://api.web3forms.com/submit', { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(data) });
          ok = (await r.json()).success === true;
        } else {
          const body = { ...data, _subject: data.subject, _replyto: data.email, _template: 'table', _captcha: 'false' };
          delete body.subject; delete body.from_name; delete body.botcheck;
          const r = await fetch(`https://formsubmit.co/ajax/${email}`, { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(body) });
          const j = await r.json(); ok = j.success === true || j.success === 'true';
        }
        if (!ok) throw new Error('not sent');
        f.reset(); msg.textContent = M.f_ok; msg.className = 'form-msg ok';
      } catch (_) { msg.textContent = M.f_err; msg.className = 'form-msg err'; }
      b.disabled = false; b.textContent = M.f_send;
    });
  }
})();
