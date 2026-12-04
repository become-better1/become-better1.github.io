const search = document.querySelector('#search');
if (search) {
  const cards = [...document.querySelectorAll('[data-search]')];
  search.addEventListener('input', () => {
    const query = search.value.trim().toLocaleLowerCase();
    let shown = 0;
    for (const card of cards) {
      card.hidden = !card.dataset.search.toLocaleLowerCase().includes(query);
      if (!card.hidden) shown++;
    }
    document.querySelector('#empty').hidden = shown !== 0;
    document.querySelector('#search-status').textContent = `共 ${shown} 篇文章`;
  });
}
if (navigator.clipboard && window.isSecureContext) {
  for (const block of document.querySelectorAll('.prose pre')) {
    const code = block.querySelector('code');
    if (!code) continue;
    const button = document.createElement('button');
    button.className = 'code-copy';
    button.type = 'button';
    button.textContent = '复制代码';
    button.addEventListener('click', async () => {
      try { await navigator.clipboard.writeText(code.textContent); button.textContent = '已复制'; }
      catch { button.textContent = '请手动选择复制'; }
      setTimeout(() => { button.textContent = '复制代码'; }, 1800);
    });
    block.prepend(button);
  }
}
