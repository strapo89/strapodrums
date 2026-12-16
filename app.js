/* Progressive enhancements. Every release and video remains a normal link. */
(() => {
  'use strict';
  document.documentElement.classList.add('js');

  const header = document.getElementById('site-header');
  const menuToggle = document.getElementById('menu-toggle');
  const nav = document.getElementById('site-nav');
  const desktop = window.matchMedia('(min-width: 800px)');
  const dialog = document.getElementById('video-dialog');
  const frame = document.getElementById('video-frame');
  const title = document.getElementById('video-title');
  const external = document.getElementById('video-external');
  let returnFocus = null;
  let previousOverflow = '';
  let scrollQueued = false;

  function setMenu(open, restoreFocus = false) {
    document.body.classList.toggle('menu-open', open);
    if (menuToggle) {
      menuToggle.setAttribute('aria-expanded', String(open));
      menuToggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
      if (restoreFocus) menuToggle.focus();
    }
  }
  if (menuToggle && nav) {
    menuToggle.hidden = false;
    menuToggle.addEventListener('click', () => {
      setMenu(menuToggle.getAttribute('aria-expanded') !== 'true');
    });
  }
  desktop.addEventListener('change', event => {
    if (event.matches) setMenu(false);
  });

  function openVideo(event, link) {
    // Direct-file and opaque previews lack a website identity for YouTube.
    // Leave the ordinary watch link intact in those environments.
    if (!/^https?:$/.test(location.protocol) || location.origin === 'null'
      || window.origin === 'null' || !dialog || !frame || !title || !external
      || typeof dialog.showModal !== 'function') return;
    const id = link.dataset.videoId;
    if (!/^[A-Za-z0-9_-]{11}$/.test(id || '')) return;

    const iframe = document.createElement('iframe');
    const url = new URL('https://www.youtube-nocookie.com/embed/' + id);
    url.searchParams.set('origin', location.origin);
    url.searchParams.set('autoplay', '1');
    url.searchParams.set('playsinline', '1');
    url.searchParams.set('rel', '0');
    if (link.dataset.videoMute === 'true') url.searchParams.set('mute', '1');
    iframe.title = link.dataset.videoTitle || link.textContent.trim();
    iframe.referrerPolicy = 'strict-origin-when-cross-origin';
    iframe.allow = 'accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture; web-share';
    iframe.allowFullscreen = true;
    iframe.src = url.toString();
    title.textContent = iframe.title;
    external.href = link.href;
    external.target = '_blank';
    external.rel = 'noopener noreferrer';
    frame.replaceChildren(iframe);
    const wasOpen = dialog.open;
    try {
      if (!wasOpen) dialog.showModal();
    } catch (_) {
      frame.replaceChildren();
      return;
    }
    event.preventDefault();
    returnFocus = link;
    if (!wasOpen) previousOverflow = document.body.style.overflow;
    document.body.style.overflow = 'hidden';
    setMenu(false);
  }

  document.addEventListener('click', event => {
    const target = event.target instanceof Element ? event.target : event.target.parentElement;
    if (!target) return;
    if (nav && nav.contains(target) && target.closest('a')) setMenu(false);
    const link = target.closest('a[data-video-id]');
    if (link && event.button === 0 && !event.metaKey && !event.ctrlKey
      && !event.shiftKey && !event.altKey && !event.defaultPrevented) openVideo(event, link);
  });

  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && document.body.classList.contains('menu-open')) {
      setMenu(false, true);
    }
  });
  const close = document.getElementById('video-close');
  if (close && dialog) close.addEventListener('click', () => dialog.close());
  if (dialog) {
    dialog.addEventListener('click', event => {
      if (event.target !== dialog) return;
      const bounds = dialog.getBoundingClientRect();
      if (event.clientX < bounds.left || event.clientX > bounds.right
        || event.clientY < bounds.top || event.clientY > bounds.bottom) dialog.close();
    });
    dialog.addEventListener('close', () => {
      if (frame) frame.replaceChildren(); // Removing the iframe stops playback.
      document.body.style.overflow = previousOverflow;
      const link = returnFocus;
      returnFocus = null;
      if (link && link.isConnected) link.focus({preventScroll: true});
    });
  }

  function updateHeader() {
    if (header) header.classList.toggle('scrolled', window.scrollY > 16);
    scrollQueued = false;
  }
  window.addEventListener('scroll', () => {
    if (!scrollQueued) {
      scrollQueued = true;
      requestAnimationFrame(updateHeader);
    }
  }, {passive: true});
  updateHeader();
  const year = document.getElementById('year');
  if (year) year.textContent = new Date().getFullYear();
})();
