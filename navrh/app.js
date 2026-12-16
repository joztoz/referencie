(() => {
  // Mobile drawer toggle
  const toggle = document.getElementById('navToggle');
  const drawer = document.getElementById('mobileDrawer');
  if (toggle && drawer) {
    const setOpen = (on) => {
      toggle.setAttribute('aria-expanded', String(on));
      drawer.classList.toggle('open', on);
      document.body.style.overflow = on ? 'hidden' : '';
    };
    toggle.addEventListener('click', () => setOpen(!drawer.classList.contains('open')));
    drawer.querySelectorAll('a').forEach(a => a.addEventListener('click', () => setOpen(false)));
    document.addEventListener('keydown', e => {
      if (e.key === 'Escape' && drawer.classList.contains('open')) setOpen(false);
    });
  }

  // Active nav link scroll-spy
  const navLinks = Array.from(document.querySelectorAll('.nav-links a[href^="#"]'));
  const sections = navLinks.map(a => document.querySelector(a.getAttribute('href'))).filter(Boolean);
  if (sections.length && 'IntersectionObserver' in window) {
    const spy = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          const id = '#' + entry.target.id;
          navLinks.forEach(a => a.classList.toggle('active', a.getAttribute('href') === id));
        }
      });
    }, { rootMargin: '-30% 0px -58% 0px' });
    sections.forEach(s => spy.observe(s));
  }

  // GhostHost media tabs
  const stageTabs = Array.from(document.querySelectorAll('[data-stage-tab]'));
  const stagePanels = Array.from(document.querySelectorAll('[data-stage-panel]'));
  if (stageTabs.length) {
    stageTabs.forEach(btn => {
      btn.addEventListener('click', () => {
        const key = btn.dataset.stageTab;
        stageTabs.forEach(b => b.setAttribute('aria-selected', String(b === btn)));
        stagePanels.forEach(p => { p.hidden = p.dataset.stagePanel !== key; });
      });
    });
  }

  // Filterable project catalogue + live search
  const filterBtns = Array.from(document.querySelectorAll('[data-cat-filter]'));
  const rows = Array.from(document.querySelectorAll('#catalogueBody tr'));
  const searchInput = document.getElementById('catSearch');
  const emptyMsg = document.getElementById('catEmpty');
  let activeCat = 'all';

  const applyFilter = () => {
    const q = (searchInput ? searchInput.value : '').trim().toLowerCase();
    let visible = 0;
    rows.forEach(tr => {
      const cat = tr.dataset.cat || '';
      const state = tr.dataset.state || '';
      const text = tr.textContent.toLowerCase();
      const matchCat = activeCat === 'all' || (activeCat === 'dev' ? state === 'dev' : cat === activeCat);
      const matchSearch = !q || text.includes(q);
      const show = matchCat && matchSearch;
      tr.hidden = !show;
      if (show) visible++;
    });
    if (emptyMsg) emptyMsg.hidden = visible > 0;
  };

  filterBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      activeCat = btn.dataset.catFilter;
      filterBtns.forEach(b => b.setAttribute('aria-pressed', String(b === btn)));
      applyFilter();
    });
  });
  if (searchInput) searchInput.addEventListener('input', applyFilter);

  // Lightbox gallery with keyboard nav
  const dialog = document.getElementById('lightbox');
  const zoomTriggers = Array.from(document.querySelectorAll('[data-zoom-src]'));
  if (dialog && typeof dialog.showModal === 'function' && zoomTriggers.length) {
    const lbImg = dialog.querySelector('.lb-img');
    const lbCap = dialog.querySelector('.lb-cap');
    const lbClose = dialog.querySelector('[data-lb-close]');
    const lbPrev = dialog.querySelector('[data-lb-prev]');
    const lbNext = dialog.querySelector('[data-lb-next]');
    let currentIndex = 0;

    const showIndex = (idx) => {
      currentIndex = (idx + zoomTriggers.length) % zoomTriggers.length;
      const el = zoomTriggers[currentIndex];
      lbImg.src = el.dataset.zoomSrc;
      lbImg.alt = el.dataset.zoomCap || '';
      lbCap.textContent = el.dataset.zoomCap || '';
    };

    zoomTriggers.forEach((el, idx) => {
      el.addEventListener('click', (e) => {
        e.preventDefault();
        showIndex(idx);
        dialog.showModal();
      });
    });

    lbClose?.addEventListener('click', () => dialog.close());
    lbPrev?.addEventListener('click', () => showIndex(currentIndex - 1));
    lbNext?.addEventListener('click', () => showIndex(currentIndex + 1));

    dialog.addEventListener('click', (e) => {
      if (e.target === dialog) dialog.close();
    });
    dialog.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowLeft') showIndex(currentIndex - 1);
      if (e.key === 'ArrowRight') showIndex(currentIndex + 1);
    });
  }

  // Subtle scroll reveal
  const reveals = Array.from(document.querySelectorAll('.reveal'));
  if (reveals.length && 'IntersectionObserver' in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add('in');
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.08 });
    reveals.forEach(el => io.observe(el));
  } else {
    reveals.forEach(el => el.classList.add('in'));
  }
})();
