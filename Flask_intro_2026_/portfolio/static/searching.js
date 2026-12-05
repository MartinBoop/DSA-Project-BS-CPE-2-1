/* Step by step animation for the searching page. */
(function () {
  var data = JSON.parse(document.getElementById('search-data').textContent);
  var root = document.getElementById('search-viz');
  var cellsEl = document.getElementById('cells');
  var caption = root.querySelector('[data-role="caption"]');
  var n = data.labels.length;
  var cells = [];

  for (var k = 0; k < n; k++) {
    var cell = document.createElement('div');
    cell.className = 'cell';
    var v = document.createElement('span');
    v.className = 'v';
    v.textContent = data.labels[k];
    var ix = document.createElement('span');
    ix.className = 'ix';
    ix.textContent = k;
    cell.appendChild(v);
    cell.appendChild(ix);
    cellsEl.appendChild(cell);
    cells.push(cell);
  }

  var seen;

  function paint(current, lo, hi, found) {
    for (var k = 0; k < n; k++) {
      var c = cells[k];
      c.classList.toggle('now', k === current);
      c.classList.toggle('seen', seen[k] && k !== current);
      c.classList.toggle('found', k === found);
      c.classList.toggle('dim', lo !== undefined && (k < lo || k > hi));
    }
  }

  function reset() {
    seen = [];
    for (var k = 0; k < n; k++) seen.push(false);
    paint(-1);
    caption.textContent = 'Looking for ' + data.target + '. Press Play to watch.';
  }

  function words(f) {
    var v = data.labels[f[0]], t = data.target;
    return v + (f[1] === 0 ? ' = ' : f[1] < 0 ? ' < ' : ' > ') + t;
  }

  function apply(f) {
    var t = data.target;
    if (f.k === 'f') {
      paint(-1, undefined, undefined, f.i);
      caption.textContent = 'Found ' + t + ' at index ' + f.i + '!';
      return;
    }
    if (f.k === 'x') {
      seen = seen.map(function () { return true; });
      paint(-1, f.lo === undefined ? undefined : f.lo, f.hi);
      if (f.lo !== undefined && f.lo > f.hi) {
        cells.forEach(function (c) { c.classList.add('dim'); });
      }
      caption.textContent = t + ' is not in the list.';
      return;
    }
    seen[f.i] = true;
    paint(f.i, f.lo, f.hi);
    var cmp = words([f.i, f.r]);
    if (f.k === 'j') {
      caption.textContent = 'Jump to index ' + f.i + ': ' + cmp + (f.r < 0
        ? ', still too small, so jump again.'
        : ', so ' + t + ' must be in the block just before it. Scan that block.');
    } else if (data.algorithm === 'binary') {
      caption.textContent = 'Middle is index ' + f.i + ': ' + cmp +
        (f.r === 0 ? ': a match!' : f.r < 0 ? ', so search the right half.' : ', so search the left half.');
    } else {
      caption.textContent = 'Checking index ' + f.i + ': ' + cmp + '.';
    }
  }

  makePlayer({
    root: root, frames: data.steps, reset: reset, apply: apply,
    speedEl: document.querySelector('select[name="speed"]')
  });
})();
