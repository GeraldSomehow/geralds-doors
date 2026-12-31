(() => {
  'use strict';
  const main = document.querySelector('[data-continuous-reader="the-impossible-address"]');
  if (!main) return;
  const audio = main.querySelector('audio');
  const route = /^\/chapters\/the-impossible-address\/[1-7]\/?$/;
  let sequence = 0;
  let current = location.pathname;
  function normalize(path) { return path.replace(/\/$/, '') + '/'; }
  async function navigate(url, push) {
    const ticket = ++sequence;
    try {
      const response = await fetch(url, { credentials: 'same-origin' });
      if (!response.ok) throw Error('Reader page unavailable');
      const doc = new DOMParser().parseFromString(await response.text(), 'text/html');
      const next = doc.querySelector('[data-continuous-reader="the-impossible-address"]');
      if (!next) throw Error('Reader structure unavailable');
      const selectors = [':scope > p', ':scope > img', ':scope > .paging'];
      const old = selectors.map(s => main.querySelector(s));
      const fresh = selectors.map(s => next.querySelector(s));
      if (old.some(x => !x) || fresh.some(x => !x)) throw Error('Reader parts missing');
      if (ticket !== sequence) return;
      if (push) history.pushState(null, '', url);
      current = location.pathname;
      old.forEach((node, i) => node.replaceWith(document.importNode(fresh[i], true)));
      document.title = doc.title;
      const heading = main.querySelector(':scope > p');
      heading.tabIndex = -1;
      heading.focus({preventScroll: true});
      window.scrollTo(0, 0);
    } catch (error) {
      if (ticket !== sequence) return;
      // Normal page navigation remains the fallback, but audio will restart.
      location.assign(url);
    }
  }
  main.addEventListener('click', event => {
    const link = event.target.closest('a[href]');
    if (!link || !link.closest('.paging') || event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey || link.target || link.hasAttribute('download')) return;
    const url = new URL(link.href, location.href);
    if (url.origin !== location.origin || !route.test(url.pathname)) return;
    event.preventDefault();
    if (normalize(url.pathname) !== normalize(current)) navigate(url.href, true);
  });
  window.addEventListener('popstate', () => {
    ++sequence;
    if (route.test(location.pathname) && normalize(location.pathname) !== normalize(current)) navigate(location.href, false);
  });
  window.addEventListener('pagehide', () => { audio.pause(); });
})();
