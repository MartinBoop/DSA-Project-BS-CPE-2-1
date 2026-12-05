/* Shared player for the sorting and searching animations.
   makePlayer({root, frames, speedEl, reset(), apply(frame), skipping(bool)}) */
(function () {
  var DELAYS = { slow: 1000, medium: 500, fast: 120 };

  window.makePlayer = function (o) {
    var root = o.root, frames = o.frames, speedEl = o.speedEl;
    var playBtn = root.querySelector('[data-act="play"]');
    var progress = root.querySelector('[data-role="progress"]');
    var pos = 0, timer = null;

    function delay() { return DELAYS[speedEl.value] || DELAYS.medium; }
    function setDuration(ms) { root.style.setProperty('--dur', ms + 'ms'); }
    function fitSpeed() { setDuration(Math.round(Math.min(delay() * 0.7, 350))); }
    function playing() { return timer !== null; }

    function show() {
      progress.textContent = 'Step ' + pos + ' of ' + frames.length;
      playBtn.textContent = playing() ? 'Pause' : (pos >= frames.length ? 'Replay' : 'Play');
    }
    function pause() { clearTimeout(timer); timer = null; show(); }

    function stepOnce() {
      if (pos >= frames.length) return false;
      o.apply(frames[pos++]);
      return pos < frames.length;
    }
    function tick() {
      timer = null;
      if (stepOnce()) timer = setTimeout(tick, delay());
      show();
    }
    function play() {
      if (pos >= frames.length) restart(false);
      timer = setTimeout(tick, 0);
      show();
    }
    function restart(autoplay) {
      pause();
      pos = 0;
      fitSpeed();
      o.reset();
      show();
      if (autoplay) play();
    }

    playBtn.addEventListener('click', function () { playing() ? pause() : play(); });
    root.querySelector('[data-act="step"]').addEventListener('click', function () {
      pause(); stepOnce(); show();
    });
    root.querySelector('[data-act="restart"]').addEventListener('click', function () { restart(true); });
    root.querySelector('[data-act="skip"]').addEventListener('click', function () {
      pause();
      setDuration(0);
      while (stepOnce()) {}
      show();
    });
    speedEl.addEventListener('change', function () {
      fitSpeed();
      if (playing()) { clearTimeout(timer); timer = setTimeout(tick, delay()); }
    });

    var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    restart(!reduce);
  };
})();
