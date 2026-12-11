const search = document.querySelector('#article-search');
if (search) {
  const cards = [...document.querySelectorAll('.lesson-card')];
  search.addEventListener('input', () => {
    const query = search.value.toLocaleLowerCase('ru').trim();
    let visible = 0;
    for (const card of cards) {
      card.hidden = !card.textContent.toLocaleLowerCase('ru').includes(query);
      if (!card.hidden) visible++;
    }
    document.querySelector('#no-results').hidden = visible > 0;
    document.querySelector('#article-count').textContent = query ? `Найдено: ${visible}` : `Опубликовано: ${cards.length}`;
  });
}
document.querySelectorAll('[data-copy]').forEach(button => {
  button.addEventListener('click', async () => {
    const text = document.getElementById(button.dataset.copy).textContent;
    const status = button.closest('.publication-kit').querySelector('.copy-status');
    try { await navigator.clipboard.writeText(text); status.textContent = 'Анонс скопирован'; }
    catch { status.textContent = 'Выделите текст анонса и скопируйте вручную или скачайте файл.'; }
  });
});
const media = [...document.querySelectorAll('audio,video')];
media.forEach(current => current.addEventListener('play', () => {
  media.filter(item => item !== current).forEach(item => item.pause());
  document.dispatchEvent(new Event('initpatch:stop-synth'));
}));
document.addEventListener('initpatch:play-synth', () => media.forEach(item => item.pause()));
document.addEventListener('visibilitychange', () => { if (document.hidden) media.forEach(item => item.pause()); });
window.addEventListener('pagehide', () => media.forEach(item => item.pause()));
