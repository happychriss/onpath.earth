(() => {
  const figure = document.querySelector('.demo-film');
  if (!figure) return;
  const frame = figure.querySelector('.demo-frame');
  const video = figure.querySelector('video');
  const button = figure.querySelector('.demo-play');
  const narrow = matchMedia('(max-width: 700px)');
  let started = false;
  function chooseFormat() {
    if (started) return;
    const format = narrow.matches ? 'portrait' : 'landscape';
    frame.dataset.format = format;
    video.width = format === 'portrait' ? 720 : 1280;
    video.height = format === 'portrait' ? 1280 : 720;
    video.poster = format === 'portrait' ? video.dataset.posterPortrait : video.dataset.posterLandscape;
    for (const source of video.querySelectorAll('source')) source.src = source.dataset[format];
    video.load();
  }
  chooseFormat();
  narrow.addEventListener('change', chooseFormat);
  button.hidden = false;
  button.addEventListener('click', () => {
    video.play().catch(() => { button.hidden = true; video.focus(); });
  });
  video.addEventListener('play', () => { started = true; button.hidden = true; });
  video.addEventListener('ended', () => { started = false; });
})();
