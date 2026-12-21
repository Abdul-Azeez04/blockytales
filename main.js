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

// Contact form: send in the background and show the result on the page
(function () {
  var form = document.querySelector('form[data-ajax]');
  if (!form || !window.fetch) return;
  var status = form.querySelector('.form-status'), btn = form.querySelector('button[type=submit]');
  function show(msg, ok) { status.hidden = false; status.textContent = msg; status.className = 'form-status ' + (ok ? 'ok' : 'bad'); }
  form.addEventListener('submit', function (ev) {
    ev.preventDefault();
    if (form._honey && form._honey.value) return;
    var data = {};
    new FormData(form).forEach(function (v, k) { data[k] = v; });
    btn.disabled = true; btn.textContent = 'Sending…';
    show('Sending your message… this can take up to a minute.', true);
    var ctrl = window.AbortController ? new AbortController() : null;
    var timer = setTimeout(function () { if (ctrl) ctrl.abort(); }, 120000);
    fetch(form.dataset.ajax, { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(data), signal: ctrl ? ctrl.signal : undefined })
      .then(function (r) { return r.json(); })
      .then(function (j) {
        if (String(j.success) === 'true') { form.reset(); show('Message sent! 📬 We’ll reply to your email soon.', true); }
        else { show('Sorry, that didn’t go through. Please message us on Messenger instead (blue Chat button).', false); }
      })
      .catch(function () { show('Sorry, that didn’t go through. Please message us on Messenger instead (blue Chat button).', false); })
      .then(function () { clearTimeout(timer); btn.disabled = false; btn.textContent = 'Send message'; });
  });
})();
