(() => {
  'use strict';
  const buttons = [...document.querySelectorAll('[data-filter]')];
  const cards = [...document.querySelectorAll('#lab-grid [data-category]')];
  const count = document.getElementById('lab-count');
  if (!buttons.length || !cards.length || !count) return;
  for (const button of buttons) {
    button.addEventListener('click', () => {
      const category = button.dataset.filter;
      buttons.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
      const shown = cards.reduce((total, card) => {
        const visible = category === 'all' || card.dataset.category === category;
        card.hidden = !visible;
        return total + Number(visible);
      }, 0);
      count.textContent = `${shown} industry ${shown === 1 ? 'app' : 'apps'}`;
    });
  }
})();
