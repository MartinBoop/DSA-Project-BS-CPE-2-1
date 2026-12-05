/* Bar graph animation for the sorting page. */
(function () {
  var data = JSON.parse(document.getElementById('sort-data').textContent);
  var root = document.getElementById('sort-viz');
  var barsEl = document.getElementById('bars');
  var caption = root.querySelector('[data-role="caption"]');
  var n = data.labels.length;

  barsEl.classList.toggle('many', n > 14);
  var bars = [];
  for (var k = 0; k < n; k++) {
    var bar = document.createElement('div');
    bar.className = 'bar';
    var val = document.createElement('span');
    val.className = 'val';
    bar.appendChild(val);
    barsEl.appendChild(bar);
    bars.push(bar);
  }

  var arr, done, mark;

  function label(id) { return data.labels[id]; }

  function draw() {
    for (var k = 0; k < n; k++) {
      var b = bars[k], id = arr[k];
      b.style.height = data.heights[id] + '%';
      b.firstChild.textContent = label(id);
      b.title = label(id);
      b.classList.toggle('done', done[k]);
      b.classList.toggle('mark', k === mark);
    }
  }
  function flash(cls, idxs) {
    bars.forEach(function (b) { b.classList.remove('cmp', 'swap'); });
    idxs.forEach(function (k) { bars[k].classList.add(cls); });
  }

  function reset() {
    arr = data.labels.map(function (_, i) { return i; });
    done = arr.map(function () { return false; });
    mark = -1;
    flash('cmp', []);
    draw();
    caption.textContent = 'Press Play to watch it sort.';
  }

  function apply(f) {
    var t = f[0], tmp;
    if (t === 'c') {
      flash('cmp', [f[1], f[2]]);
      caption.textContent = 'Comparing ' + label(arr[f[1]]) + ' and ' + label(arr[f[2]]);
    } else if (t === 's') {
      tmp = arr[f[1]]; arr[f[1]] = arr[f[2]]; arr[f[2]] = tmp;
      flash('swap', [f[1], f[2]]);
      caption.textContent = 'Swapping ' + label(arr[f[1]]) + ' and ' + label(arr[f[2]]);
    } else if (t === 'w') {
      arr[f[1]] = f[2];
      flash('swap', [f[1]]);
      caption.textContent = 'Placing ' + label(f[2]) + ' into position ' + (f[1] + 1);
    } else if (t === 'p') {
      mark = f[1];
      flash('cmp', []);
      caption.textContent = 'Keeping an eye on ' + label(arr[mark]);
    } else if (t === 'd') {
      done[f[1]] = true;
      mark = -1;
      flash('cmp', []);
      caption.textContent = label(arr[f[1]]) + ' is in its final place';
    } else if (t === 'all') {
      done = done.map(function () { return true; });
      mark = -1;
      flash('cmp', []);
      caption.textContent = 'Sorted!';
    }
    draw();
  }

  makePlayer({
    root: root, frames: data.steps, reset: reset, apply: apply,
    speedEl: document.querySelector('select[name="speed"]')
  });
})();
