// Links remain usable without JavaScript; the native dialog adds an accessible viewer.
(() => {
  const viewer = document.getElementById('media-viewer');
  if (!viewer || typeof viewer.showModal !== 'function') return;
  const image = document.getElementById('media-image');
  const caption = document.getElementById('media-caption');
  const original = document.getElementById('media-original');
  let trigger;
  document.querySelectorAll('[data-gallery]').forEach(link => {
    link.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      trigger = link;
      image.src = link.href;
      image.alt = link.dataset.caption;
      caption.textContent = link.dataset.caption;
      original.href = link.href;
      viewer.showModal();
      document.body.classList.add('viewer-open');
    });
  });
  viewer.querySelector('.viewer-close').addEventListener('click', () => viewer.close());
  viewer.addEventListener('click', event => {
    if (event.target !== viewer) return;
    const box = viewer.getBoundingClientRect();
    if (event.clientX < box.left || event.clientX > box.right || event.clientY < box.top || event.clientY > box.bottom) viewer.close();
  });
  viewer.addEventListener('close', () => {
    document.body.classList.remove('viewer-open');
    image.removeAttribute('src');
    trigger?.focus({preventScroll:true});
  });
})();
