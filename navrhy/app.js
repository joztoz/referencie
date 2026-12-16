(() => {
  const root = document.documentElement;
  const $ = sel => document.querySelector(sel);
  const menu = $('#menu');
  const links = $('#links');
  const setOpen = on => {
    menu.setAttribute('aria-expanded', String(on));
    links.classList.toggle('open', on);
  };
  menu.addEventListener('click', () => {
    const opening = !links.classList.contains('open');
    setOpen(opening);
    if (opening) links.querySelector('a').focus({preventScroll: true});
  });
  document.addEventListener('click', e => {
    if (!menu.contains(e.target)) setOpen(false);
  });
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && links.classList.contains('open')) {
      setOpen(false);
      menu.focus();
    }
  });
  document.addEventListener('focusin', e => {
    if (!e.target.closest('header')) setOpen(false);
  });

  const tabs = Array.from(document.querySelectorAll('[data-filter]'));
  const anchor = location.hash.slice(1);
  const lang = $('[data-lang]');
  const params = new URLSearchParams(location.search);
  let asList = params.get('view') === 'list';
  if (tabs.length) {
    const layouts = Array.from(document.querySelectorAll('[data-layout]'));
    const drawLayout = () => {
      if (!layouts.length) return;
      $('#work').classList.toggle('as-list',asList);
      layouts.forEach(btn => btn.setAttribute('aria-pressed',String((btn.dataset.layout === 'list') === asList)));
      lang.search = asList ? '?view=list' : '';
    };
    const cards = Array.from(document.querySelectorAll('[data-key]'));
    const filters = tabs.map(el => el.dataset.filter);
    const filter = name => {
      const current = filters.includes(name) ? name : 'selected';
      const filtered = current !== 'selected';
      let count = 0;
      tabs.forEach(tab => {
        if (tab.dataset.filter === current) tab.setAttribute('aria-current','true');
        else tab.removeAttribute('aria-current');
      });
      cards.forEach(card => {
        const show = current === 'all' || card.dataset.category === current ||
          (!filtered && card.classList.contains('pick'));
        card.hidden = !show;
        const url = new URL(card.querySelector('a').href);
        url.search = filtered ? '?from=' + current : '';
        if (asList && layouts.length) url.searchParams.set('view','list');
        card.querySelector('a').href = url.href;
        if (show) count++;
      });
      $('.allbutton').hidden = current === 'all';
      $('#cards').classList.add('ready');
      $('#results').textContent = root.lang === 'sk' ? 'Počet zobrazených projektov je ' + count : count + ' projects shown';
      lang.hash = filtered || asList ? current : '';
    };
    const route = () => {
      const name = location.hash.slice(1);
      const old = {lab:'dispatcher'};
      const key = old[name] || name;
      if (cards.some(card => card.dataset.key === key)) {
        const item = cards.find(card => card.dataset.key === key);
        const destination = new URL(item.querySelector('a').href);
        destination.search = '';
        location.replace(destination.href);
        return;
      }
      if (['about','small','contact','top','featured'].includes(name)) lang.hash = name;
      if (filters.includes(name)) {
        filter(name);
        $('#work').scrollIntoView({behavior:'instant'});
      } else if (name === 'small') {
        $('#small').open = true;
        $('#small').scrollIntoView({behavior:'instant'});
      } else if (!name) filter('selected');
    };
    layouts.forEach(btn => btn.addEventListener('click', () => {
      asList = btn.dataset.layout === 'list';
      let category = $('.filter[aria-current]').dataset.filter;
      drawLayout();
      filter(category);
      const url = new URL(location.href);
      url.search = asList ? '?view=list' : '';
      url.hash = category;
      history.replaceState(null,'',url);
      const pos = $('#work').getBoundingClientRect().top;
      if (pos < 0 || pos > innerHeight * 0.4) $('#work').scrollIntoView({behavior:'instant'});
    }));
    drawLayout();
    filter(anchor);
    route();
    window.addEventListener('hashchange',route);
    document.querySelectorAll('a[href="#small"]').forEach(a => a.addEventListener('click', () => {
      $('#small').open = true;
    }));
    document.querySelectorAll('.filters a,.allbutton a,[data-all],.figures a[href="#apps"]').forEach(tab => {
      tab.addEventListener('click', e => {
        if(e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button !== 0) return;
        e.preventDefault();
        const name = tab.hash.slice(1);
        const fromBottom = tab.closest('.allbutton');
        const y = $('#work').getBoundingClientRect().top;
        filter(name);
        history.replaceState(null, '', '#' + name);
        if (fromBottom || tab.closest('.opening,.figures') || y < 0 || y > innerHeight * 0.45) {
          $('#work').scrollIntoView({behavior:'instant'});
        }
        if (fromBottom) $('.filter[aria-current]').focus({preventScroll:true});
      });
    });
  } else {
    const from = params.get('from');
    if(asList){
      $('[data-back]').search = '?view=list';
      lang.search = '?view=list';
    }
    if (['all','apps','web','hardware','systems'].includes(from)) {
      $('[data-back]').hash = from;
      lang.search = '?from=' + from + (asList ? '&view=list' : '');
    }
  }

  const modal = $('dialog');
  if (modal && typeof modal.showModal === 'function') {
    const img = modal.querySelector('img');
    document.querySelectorAll('.zoom').forEach(a => a.addEventListener('click', e => {
      if(e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button !== 0) return;
      e.preventDefault();
      img.src = a.href;
      img.alt = a.querySelector('img').alt || a.getAttribute('aria-label');
      modal.showModal();
    }));
    modal.addEventListener('click', e => {
      if (e.target !== img) modal.close();
    });
  }
})();
