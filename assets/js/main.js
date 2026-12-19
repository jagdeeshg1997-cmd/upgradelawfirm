(function () {
  var openExternal = function (url) { var a = document.createElement('a'); a.setAttribute('data-no-track', ''); a.href = url; a.target = '_blank'; a.rel = 'noopener'; document.body.appendChild(a); a.click(); a.remove(); };
  document.documentElement.classList.remove('no-js');

  /* ------------------------------------------------------------------
   * Action tracking (CRM / analytics hook) — see TRACKING.md
   * Every call, WhatsApp, enquiry, consultation and document action
   * goes through ULF.track(action, details). To connect a CRM later,
   * set ULF.config.endpoint to its URL, or listen for the
   * 'ulf:track' browser event, or read window.dataLayer.
   * ------------------------------------------------------------------ */
  var ULF = window.ULF = window.ULF || {};
  ULF.config = ULF.config || { endpoint: '', debug: false };
  var page = document.body.getAttribute('data-page') || 'unknown';
  var zoneOf = function (el) {
    var z = el.closest('[data-zone]');
    if (z) return z.getAttribute('data-zone');
    var sec = el.closest('section[aria-labelledby], section[id], form, .practice-block, .svc, .team-card');
    if (!sec) return 'page';
    return sec.getAttribute('aria-labelledby') || sec.id || sec.className.split(' ')[0];
  };
  ULF.track = function (action, details) {
    var evt = Object.assign({ action: action, page: page, time: new Date().toISOString(), url: location.href, referrer: document.referrer || '' }, details || {});
    // Analytics gets no personal details: the 'lead' block goes only to the CRM endpoint and the ulf:track event
    try { var dl = Object.assign({ event: 'ulf_' + action }, evt); delete dl.lead; (window.dataLayer = window.dataLayer || []).push(dl); } catch (e) {}
    try { document.dispatchEvent(new CustomEvent('ulf:track', { detail: evt })); } catch (e) {}
    if (ULF.config.endpoint) {
      try {
        var body = JSON.stringify(evt);
        if (navigator.sendBeacon) navigator.sendBeacon(ULF.config.endpoint, new Blob([body], { type: 'application/json' }));
        else fetch(ULF.config.endpoint, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: body, keepalive: true });
      } catch (e) {}
    }
    if (ULF.config.debug && window.console) console.log('[ULF track]', evt);
    return evt;
  };
  // Classify every link click automatically; data-track / data-service on an element override the guess
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a[href], [data-track]');
    if (!a || a.hasAttribute('data-no-track')) return;
    var href = a.getAttribute('href') || '';
    var action = a.getAttribute('data-track');
    var service = a.getAttribute('data-service') || '';
    if (!action) {
      if (href.indexOf('tel:') === 0) action = 'call_click';
      else if (href.indexOf('wa.me') > -1) action = 'whatsapp_click';
      else if (href.indexOf('mailto:') === 0) action = 'email_click';
      else if (href.indexOf('contact.html?service=') > -1) { action = 'enquire_click'; service = service || decodeURIComponent(href.split('service=')[1] || ''); }
      else if (href.indexOf('contact.html') > -1 && a.classList.contains('btn')) action = 'book_consultation_click';
      else if (href.indexOf('land-legal-opinion.html') > -1 && a.classList.contains('btn')) action = 'documents_checklist_click';
      else return;
    }
    if (!service) { var blk = a.closest('[data-service-name]'); if (blk) service = blk.getAttribute('data-service-name'); }
    ULF.track(action, { zone: zoneOf(a), label: (a.getAttribute('aria-label') || a.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 80), service: service });
  }, true);

  // Sticky header shadow
  var header = document.querySelector('.site-header');
  var onScroll = function () { if (header) header.classList.toggle('is-scrolled', window.scrollY > 8); };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // Mobile menu
  var toggle = document.querySelector('.menu-toggle');
  var nav = document.getElementById('site-nav');
  if (toggle && nav) {
    var setOpen = function (open) {
      if (open) nav.style.top = header.offsetHeight + 'px';
      nav.classList.toggle('is-open', open);
      toggle.setAttribute('aria-expanded', String(open));
      toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
      toggle.querySelector('.i-menu').style.display = open ? 'none' : '';
      toggle.querySelector('.i-close').style.display = open ? '' : 'none';
    };
    toggle.addEventListener('click', function () { setOpen(!nav.classList.contains('is-open')); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && nav.classList.contains('is-open')) { setOpen(false); toggle.focus(); } });
    nav.addEventListener('click', function (e) { if (e.target.closest('a')) setOpen(false); });
    window.addEventListener('resize', function () { if (window.innerWidth > 1200 && nav.classList.contains('is-open')) setOpen(false); });
    // Tap anywhere outside the menu to close it
    document.addEventListener('click', function (e) { if (nav.classList.contains('is-open') && !nav.contains(e.target) && !toggle.contains(e.target)) setOpen(false); });
  }

  // Stagger siblings that reveal together
  document.querySelectorAll('.why-grid, .steps, .value-grid, .doc-grid, .faq, .card-grid, .pillars, .team-grid, .svc-grid').forEach(function (g) {
    Array.prototype.forEach.call(g.children, function (c, i) { c.style.setProperty('--d', (i % 4) * 80 + 'ms'); });
  });

  // Scroll reveal
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var items = document.querySelectorAll('.reveal');
  if (reduce || !('IntersectionObserver' in window)) {
    items.forEach(function (el) { el.classList.add('is-visible'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) { entry.target.classList.add('is-visible'); io.unobserve(entry.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    items.forEach(function (el) { io.observe(el); });
  }

  // Bar Council of India disclaimer (shown once per visitor)
  var KEY = 'ulf-disclaimer-accepted';
  var modal = document.getElementById('disclaimer');
  if (modal) {
    var accepted = false;
    try { accepted = localStorage.getItem(KEY) === '1'; } catch (e) {}
    if (!accepted) {
      modal.hidden = false;
      document.body.style.overflow = 'hidden';
      var agree = modal.querySelector('[data-agree]');
      if (agree) agree.focus();
      modal.addEventListener('keydown', function (e) {
        if (e.key !== 'Tab') return;
        var f = modal.querySelectorAll('a, button');
        var first = f[0], last = f[f.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      });
      agree && agree.addEventListener('click', function () {
        try { localStorage.setItem(KEY, '1'); } catch (e) {}
        modal.hidden = true;
        document.body.style.overflow = '';
      });
    }
  }

  // Consultation form: validate, then hand off to WhatsApp or email (no server needed)
  var form = document.getElementById('consult-form');
  if (form) {
    var PHONE = form.getAttribute('data-whatsapp');
    var EMAIL = form.getAttribute('data-email');
    var fields = ['name', 'phone', 'service', 'message'];

    var validate = function (name) {
      var input = form.elements[name];
      var wrap = input.closest('.field');
      var ok = true;
      var v = input.value.trim();
      if (input.required && !v) ok = false;
      if (ok && name === 'phone' && v && !/^[+\d][\d\s-]{7,}$/.test(v)) ok = false;
      if (ok && name === 'email' && v && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v)) ok = false;
      wrap.classList.toggle('has-error', !ok);
      input.setAttribute('aria-invalid', String(!ok));
      return ok;
    };
    fields.concat(['email']).forEach(function (n) {
      var el = form.elements[n];
      if (el) el.addEventListener('blur', function () { if (el.value.trim() || el.closest('.field').classList.contains('has-error')) validate(n); });
    });

    var buildText = function () {
      var g = function (n) { return (form.elements[n] && form.elements[n].value.trim()) || '-'; };
      return 'Consultation request - Upgrade Law Firm\n' +
        'Name: ' + g('name') + '\nPhone: ' + g('phone') + '\nEmail: ' + g('email') +
        '\nService: ' + g('service') + '\nCity: ' + g('city') + '\n\n' + g('message');
    };
    var check = function () {
      var ok = true, firstBad = null;
      fields.concat(['email']).forEach(function (n) { if (form.elements[n] && !validate(n)) { ok = false; firstBad = firstBad || form.elements[n]; } });
      var c = form.elements.consent;
      if (c && !c.checked) { ok = false; firstBad = firstBad || c; c.closest('.consent').style.color = '#b42318'; }
      else if (c) { c.closest('.consent').style.color = ''; }
      if (firstBad) firstBad.focus();
      return ok;
    };
    var status = form.querySelector('.form-status');

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!check()) { status.textContent = 'Please fix the highlighted fields.'; return; }
      status.textContent = 'Opening WhatsApp with your message…';
      ULF.track('consultation_submit', { channel: 'whatsapp', zone: 'consultation-form', service: form.elements.service.value, lead: { name: form.elements.name.value.trim(), phone: form.elements.phone.value.trim(), email: (form.elements.email.value || '').trim(), city: form.elements.city.value, message: form.elements.message.value.trim() } });
      openExternal('https://wa.me/' + PHONE + '?text=' + encodeURIComponent(buildText()));
    });
    var mailBtn = form.querySelector('[data-send-email]');
    mailBtn && mailBtn.addEventListener('click', function () {
      if (!check()) { status.textContent = 'Please fix the highlighted fields.'; return; }
      status.textContent = 'Opening your email app…';
      ULF.track('consultation_submit', { channel: 'email', zone: 'consultation-form', service: form.elements.service.value });
      window.location.href = 'mailto:' + EMAIL + '?subject=' + encodeURIComponent('Consultation request - ' + form.elements.service.value) + '&body=' + encodeURIComponent(buildText());
    });

    // Preselect service from ?service=
    var params = new URLSearchParams(location.search);
    var svc = params.get('service');
    if (svc && form.elements.service) {
      Array.prototype.forEach.call(form.elements.service.options, function (o) { if (o.value === svc) o.selected = true; });
    }
  }

  // Print checklist
  document.querySelectorAll('[data-print]').forEach(function (b) { b.addEventListener('click', function () { window.print(); }); });

  // Scroll progress + back to top
  var bar = document.querySelector('.scroll-progress span');
  var toTop = document.querySelector('.to-top');
  var ticking = false;
  var onScroll2 = function () {
    var h = document.documentElement.scrollHeight - window.innerHeight;
    var p = h > 0 ? window.scrollY / h : 0;
    if (bar) bar.style.transform = 'scaleX(' + p + ')';
    if (toTop) toTop.classList.toggle('is-visible', window.scrollY > 600);
    ticking = false;
  };
  window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(onScroll2); } }, { passive: true });
  onScroll2();
  toTop && toTop.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }); document.querySelector('.brand').focus({ preventScroll: true }); });

  // Mega menu
  var mega = document.querySelector('.has-mega');
  if (mega) {
    var mBtn = mega.querySelector('.mega-toggle');
    var closeT;
    var setMega = function (open) { mega.classList.toggle('is-open', open); mBtn.setAttribute('aria-expanded', String(open)); };
    var desktop = function () { return window.matchMedia('(min-width: 1201px) and (hover: hover)').matches; };
    mega.addEventListener('mouseenter', function () { if (desktop()) { clearTimeout(closeT); setMega(true); } });
    mega.addEventListener('mouseleave', function () { if (desktop()) closeT = setTimeout(function () { setMega(false); }, 180); });
    mBtn.addEventListener('click', function (e) { e.stopPropagation(); setMega(!mega.classList.contains('is-open')); });
    mega.addEventListener('focusout', function (e) { if (desktop() && !mega.contains(e.relatedTarget)) setMega(false); });
    document.addEventListener('click', function (e) { if (!mega.contains(e.target)) setMega(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && mega.classList.contains('is-open')) { setMega(false); mBtn.focus(); } });
  }

  // Practice explorer tabs (home)
  var tabs = Array.prototype.slice.call(document.querySelectorAll('.ex-tab'));
  if (tabs.length) {
    var select = function (tab, focus) {
      tabs.forEach(function (t) {
        var on = t === tab;
        t.setAttribute('aria-selected', String(on));
        t.tabIndex = on ? 0 : -1;
        document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
      });
      if (focus) tab.focus();
      if (window.innerWidth <= 900) tab.scrollIntoView({ block: 'nearest', inline: 'center', behavior: reduce ? 'auto' : 'smooth' });
    };
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { select(t); });
      t.addEventListener('keydown', function (e) {
        var k = e.key, n = null;
        if (k === 'ArrowDown' || k === 'ArrowRight') n = tabs[(i + 1) % tabs.length];
        else if (k === 'ArrowUp' || k === 'ArrowLeft') n = tabs[(i - 1 + tabs.length) % tabs.length];
        else if (k === 'Home') n = tabs[0]; else if (k === 'End') n = tabs[tabs.length - 1];
        if (n) { e.preventDefault(); select(n, true); }
      });
    });
  }

  // Practice page: filters + scrollspy
  var chips = document.querySelectorAll('.chip[data-filter]');
  var blocks = Array.prototype.slice.call(document.querySelectorAll('.practice-list .practice-block'));
  if (chips.length && blocks.length) {
    var countEl = document.querySelector('.filter-count');
    var applyFilter = function (f) {
      var shown = 0, first = true;
      blocks.forEach(function (b) {
        var on = f === 'all' || b.dataset.cat === f;
        b.hidden = !on; b.classList.remove('first-visible');
        if (on) { shown++; if (first) { b.classList.add('first-visible'); first = false; } b.classList.add('is-visible'); }
      });
      document.querySelectorAll('.side-nav li').forEach(function (li) { li.hidden = !(f === 'all' || li.dataset.cat === f); });
      chips.forEach(function (c) { var on = c.dataset.filter === f; c.classList.toggle('is-active', on); c.setAttribute('aria-pressed', String(on)); });
      if (countEl) countEl.textContent = 'Showing ' + shown + ' of ' + blocks.length + ' services';
    };
    chips.forEach(function (c) { c.addEventListener('click', function () { applyFilter(c.dataset.filter); }); });
    applyFilter('all');
    var sideLinks = document.querySelectorAll('.side-nav a');
    if ('IntersectionObserver' in window && sideLinks.length) {
      var spy = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) {
          if (en.isIntersecting) sideLinks.forEach(function (a) { a.classList.toggle('is-active', a.getAttribute('href') === '#' + en.target.id); });
        });
      }, { rootMargin: '-35% 0px -60% 0px' });
      blocks.forEach(function (b) { spy.observe(b); });
    }
    if (location.hash) { var t = document.querySelector(location.hash); if (t && t.hidden) applyFilter('all'); }
  }

  // Land legal opinion document tracker
  var tracker = document.getElementById('doc-tracker');
  if (tracker) {
    var boxes = Array.prototype.slice.call(document.querySelectorAll('.doc-check input'));
    var DKEY = 'ulf-doc-tracker';
    var saved = [];
    try { saved = JSON.parse(localStorage.getItem(DKEY) || '[]'); } catch (e) {}
    boxes.forEach(function (b) { b.checked = saved.indexOf(b.id) > -1; });
    var meter = tracker.querySelector('.meter'), fill = meter.querySelector('span'), cnt = tracker.querySelector('[data-count]');
    var update = function () {
      var n = boxes.filter(function (b) { return b.checked; }).length;
      fill.style.width = (n / boxes.length * 100) + '%';
      meter.setAttribute('aria-valuenow', n);
      cnt.textContent = n;
      tracker.classList.toggle('is-complete', n === boxes.length);
      try { localStorage.setItem(DKEY, JSON.stringify(boxes.filter(function (b) { return b.checked; }).map(function (b) { return b.id; }))); } catch (e) {}
    };
    boxes.forEach(function (b) { b.addEventListener('change', update); });
    update();
    tracker.querySelector('[data-reset]').addEventListener('click', function () { boxes.forEach(function (b) { b.checked = false; }); update(); });
    tracker.querySelector('[data-send-status]').addEventListener('click', function () {
      var ready = boxes.filter(function (b) { return b.checked; }).map(function (b) { return '[x] ' + b.dataset.doc; });
      var pending = boxes.filter(function (b) { return !b.checked; }).map(function (b) { return '[ ] ' + b.dataset.doc; });
      var txt = 'Hello, I would like a land legal opinion.\n\nDocuments ready (' + ready.length + '/' + boxes.length + '):\n' + (ready.join('\n') || '-') + '\n\nStill to collect:\n' + (pending.join('\n') || 'None');
      ULF.track('documents_status_send', { channel: 'whatsapp', zone: 'document-tracker', service: 'Property Title Verification & Legal Opinion', ready: ready.length, total: boxes.length });
      openExternal('https://wa.me/917604833814?text=' + encodeURIComponent(txt));
    });
  }


  // Careers: pick the role from "Apply" buttons, send the application via WhatsApp
  var cForm = document.getElementById('career-form');
  if (cForm) {
    var roleSel = cForm.querySelector('#c-role');
    document.querySelectorAll('[data-apply]').forEach(function (b) {
      b.addEventListener('click', function () { roleSel.value = b.getAttribute('data-apply'); });
    });
    var cFields = ['name', 'phone', 'role', 'qual'];
    var cCheck = function (n) {
      var el = cForm.elements[n], v = el.value.trim();
      var ok = n === 'phone' ? /^[+\d][\d\s-]{7,}$/.test(v) : v.length > 0;
      el.closest('.field').classList.toggle('has-error', !ok);
      return ok;
    };
    cForm.addEventListener('submit', function (e) {
      e.preventDefault();
      var bad = cFields.filter(function (n) { return !cCheck(n); });
      var status = cForm.querySelector('.form-status');
      if (bad.length) { status.textContent = 'Please complete the highlighted fields.'; cForm.elements[bad[0]].focus(); return; }
      var f = cForm.elements;
      var txt = 'Job application: ' + f.role.value + '\n\nName: ' + f.name.value.trim() + '\nPhone: ' + f.phone.value.trim() +
        '\nQualification: ' + f.qual.value.trim() + '\nExperience: ' + f.exp.value + (f.city.value.trim() ? '\nCity: ' + f.city.value.trim() : '') + (f.loc.value ? '\nPreferred location: ' + f.loc.value : '') +
        (f.message.value.trim() ? '\n\nAbout me: ' + f.message.value.trim() : '') + '\n\nI will attach my resume in this chat.';
      if (window.ULF) ULF.track('career_apply_submit', { channel: 'whatsapp', zone: 'careers', position: f.role.value });
      openExternal('https://wa.me/' + cForm.getAttribute('data-whatsapp') + '?text=' + encodeURIComponent(txt));
      status.textContent = 'WhatsApp is opening with your application. Please attach your resume before sending.';
    });
  }

  // Team photos: show assets/img/team/<name>.jpg when it exists, initials otherwise
  document.querySelectorAll('.avatar[data-photo]').forEach(function (av) {
    var img = new Image();
    img.onload = function () { img.alt = av.dataset.alt || ''; av.appendChild(img); av.classList.add('has-photo'); };
    img.src = av.dataset.photo;
  });

  // Team filter by location
  var tChips = document.querySelectorAll('[data-tfilter]');
  var tCards = Array.prototype.slice.call(document.querySelectorAll('.team-grid .team-card'));
  var tCount = document.querySelector('.team-count');
  var applyTeam = function (c) {
    var n = 0;
    tCards.forEach(function (card) { var on = c === 'all' || card.dataset.city === c; card.hidden = !on; if (on) { n++; card.classList.add('is-visible'); } });
    tChips.forEach(function (b) { var on = b.dataset.tfilter === c; b.classList.toggle('is-active', on); b.setAttribute('aria-pressed', String(on)); });
    if (tCount) tCount.textContent = c === 'all' ? n + ' team members' : n + (n === 1 ? ' team member' : ' team members') + ' in ' + c;
  };
  if (tChips.length) { tChips.forEach(function (b) { b.addEventListener('click', function () { applyTeam(b.dataset.tfilter); }); }); applyTeam('all'); }

  // Presentation mode: one profile per slide
  var present = document.getElementById('present');
  var presentBtn = document.querySelector('[data-present]');
  if (present && presentBtn) {
    var stage = present.querySelector('.present-stage'), dots = present.querySelector('.present-dots'), pc = present.querySelector('.present-count');
    var slides = [], cur = 0, lastFocus = null;
    var esc = function (t) { var d = document.createElement('div'); d.textContent = t; return d.innerHTML; };
    var build = function () {
      slides = [];
      var lead = document.querySelector('.team-lead');
      if (lead) slides.push({ av: lead.querySelector('.avatar').outerHTML, name: lead.querySelector('h2').textContent, role: lead.querySelector('.team-quals').textContent, extra: lead.querySelector('.team-tags').outerHTML, city: 'Hosur' });
      tCards.filter(function (c) { return !c.hidden; }).forEach(function (c) {
        slides.push({ av: c.querySelector('.avatar').outerHTML, name: c.querySelector('h3').textContent, role: c.querySelector('.team-role').textContent, extra: '', city: c.dataset.city });
      });
      dots.innerHTML = slides.map(function (s, i) { return '<button type="button" aria-label="Show ' + esc(s.name) + '"></button>'; }).join('');
      Array.prototype.forEach.call(dots.children, function (d, i) { d.addEventListener('click', function () { show(i); }); });
    };
    var pin = document.querySelector('.team-city svg');
    var pinSvg = pin ? pin.outerHTML : '';
    var show = function (i) {
      cur = (i + slides.length) % slides.length;
      var s = slides[cur];
      stage.innerHTML = '<div class="slide">' + s.av + '<div><h2>' + esc(s.name) + '</h2><p class="team-role">' + esc(s.role) + '</p>' + s.extra + '<p class="team-city">' + pinSvg + esc(s.city) + '</p><span class="slide-firm">Upgrade Law Firm</span></div></div>';
      pc.textContent = (cur + 1) + ' / ' + slides.length;
      Array.prototype.forEach.call(dots.children, function (d, k) { d.setAttribute('aria-current', String(k === cur)); });
    };
    var open = function () { ULF.track('team_presentation_open', { zone: 'team' }); lastFocus = document.activeElement; build(); show(0); present.hidden = false; document.body.style.overflow = 'hidden'; present.querySelector('.present-close').focus(); };
    var close = function () { present.hidden = true; document.body.style.overflow = ''; if (lastFocus) lastFocus.focus(); };
    presentBtn.addEventListener('click', open);
    present.querySelector('.present-close').addEventListener('click', close);
    present.querySelector('[data-prev]').addEventListener('click', function () { show(cur - 1); });
    present.querySelector('[data-next]').addEventListener('click', function () { show(cur + 1); });
    document.addEventListener('keydown', function (e) {
      if (present.hidden) return;
      if (e.key === 'Escape') close();
      else if (e.key === 'ArrowRight' || e.key === 'PageDown' || e.key === ' ') { e.preventDefault(); show(cur + 1); }
      else if (e.key === 'ArrowLeft' || e.key === 'PageUp') { e.preventDefault(); show(cur - 1); }
    });
    var tx = null;
    stage.addEventListener('touchstart', function (e) { tx = e.touches[0].clientX; }, { passive: true });
    stage.addEventListener('touchend', function (e) { if (tx === null) return; var dx = e.changedTouches[0].clientX - tx; if (Math.abs(dx) > 50) show(cur + (dx < 0 ? 1 : -1)); tx = null; });
  }

  // Home services grid: category filter
  var segs = document.querySelectorAll('[data-sfilter]');
  if (segs.length) {
    var svcs = document.querySelectorAll('.svc-grid .svc');
    segs.forEach(function (b) {
      b.addEventListener('click', function () {
        var f = b.dataset.sfilter;
        svcs.forEach(function (c) { var on = f === 'all' || c.dataset.cat === f; c.hidden = !on; if (on) c.classList.add('is-visible'); });
        segs.forEach(function (x) { var on = x === b; x.classList.toggle('is-active', on); x.setAttribute('aria-pressed', String(on)); });
      });
    });
  }

  // Year
  document.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
