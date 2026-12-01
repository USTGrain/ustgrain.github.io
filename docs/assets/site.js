(() => {
  const filterButtons = [...document.querySelectorAll('[data-filter]')];
  const groups = [...document.querySelectorAll('[data-group]')];
  const count = document.getElementById('results-count');
  function applyFilter(topic) {
    filterButtons.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.filter === topic)));
    let total = 0;
    groups.forEach(group => {
      const show = topic === 'all' || group.dataset.group === topic;
      group.hidden = !show;
      if (show) total += group.querySelectorAll('.paper').length;
    });
    if (count) count.textContent = `${total} selected ${total === 1 ? 'work' : 'works'}`;
  }
  filterButtons.forEach(button => button.addEventListener('click', () => applyFilter(button.dataset.filter)));
  document.querySelectorAll('[data-focus]').forEach(link => link.addEventListener('click', () => applyFilter(link.dataset.focus)));
  function syncHash() {
    const selected = groups.find(group => `#${group.id}` === location.hash);
    if (selected && selected.hidden) applyFilter(selected.dataset.group);
  }
  window.addEventListener('hashchange', syncHash);
  syncHash();
})();
