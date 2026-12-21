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
