// Poll: "Would YOU break the rule?"
document.querySelectorAll('[data-poll]').forEach(function (poll) {
  var answer = poll.querySelector('.answer');
  poll.querySelectorAll('.choice').forEach(function (btn) {
    btn.addEventListener('click', function () {
      poll.querySelectorAll('.choice').forEach(function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); });
      answer.querySelector('p').textContent = btn.dataset.line;
      answer.querySelector('a').href = btn.dataset.href;
      answer.hidden = false;
    });
  });
});

// Episode filters
var grid = document.querySelector('[data-episodes]');
if (grid) {
  var count = document.querySelector('[data-count]');
  document.querySelectorAll('.filter').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var f = btn.dataset.filter, n = 0;
      document.querySelectorAll('.filter').forEach(function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); });
      grid.querySelectorAll('.card').forEach(function (c) {
        var k = c.dataset.kind;
        var show = f === 'all' || k === f || (f === 'new' && k === 'soon');
        c.hidden = !show;
        if (show) n++;
      });
      count.textContent = n;
    });
  });
}

// In-site player: plays YouTube Shorts in a dialog instead of leaving the site
(function () {
  var dlg = document.querySelector('.player');
  if (!dlg || !dlg.showModal) return;
  var frame = dlg.querySelector('.player-frame'), title = dlg.querySelector('[data-ptitle]'), link = dlg.querySelector('[data-plink]');
  function close() { frame.innerHTML = ''; if (dlg.open) dlg.close(); }
  document.addEventListener('click', function (ev) {
    var a = ev.target.closest('[data-yt]');
    if (!a || ev.ctrlKey || ev.metaKey || ev.shiftKey) return;
    ev.preventDefault();
    var id = a.dataset.yt;
    title.textContent = a.dataset.title || 'Blocky Tales';
    link.href = 'https://youtube.com/shorts/' + id;
    frame.innerHTML = '<iframe src="https://www.youtube-nocookie.com/embed/' + id + '?autoplay=1&rel=0&playsinline=1" title="' + title.textContent + '" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>';
    dlg.showModal();
  });
  dlg.querySelector('.player-x').addEventListener('click', close);
  dlg.addEventListener('click', function (ev) { if (ev.target === dlg) close(); });
  dlg.addEventListener('close', function () { frame.innerHTML = ''; });
})();
