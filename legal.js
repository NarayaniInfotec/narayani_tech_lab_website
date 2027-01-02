(() => {
  const root = document.documentElement;
  const year = document.getElementById('year');
  if (year) year.textContent = new Date().getFullYear();
  try { const saved = localStorage.getItem('nt'); if (saved) root.dataset.t = saved; } catch (_) {}
  const toggle = document.getElementById('tg');
  if (toggle) toggle.addEventListener('click', () => {
    const theme = root.dataset.t === 'dark' ? 'light' : 'dark';
    root.dataset.t = theme;
    try { localStorage.setItem('nt', theme); } catch (_) {}
  });
})();
