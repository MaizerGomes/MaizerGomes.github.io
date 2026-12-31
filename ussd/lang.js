// Portuguese is in the markup; English comes from data-en. The choice is kept across visits.
{
  const nodes = [...document.querySelectorAll('[data-en]')];
  nodes.forEach(n => n.dataset.pt = n.textContent);
  const button = document.getElementById('lang');
  const show = to => {
    document.documentElement.lang = to;
    nodes.forEach(n => n.textContent = n.dataset[to]);
    button.textContent = to === 'pt' ? 'English' : 'Português';
    document.dispatchEvent(new CustomEvent('langchange', { detail: to }));
  };
  button.onclick = () => {
    const to = document.documentElement.lang === 'pt' ? 'en' : 'pt';
    try { localStorage.setItem('lang', to); } catch (e) {}
    show(to);
  };
  let saved = null;
  try { saved = localStorage.getItem('lang'); } catch (e) {}
  if (saved === 'en') show('en');
}
