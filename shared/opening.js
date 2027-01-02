/**
 * VubOpening: The Flyover, the home page's opening film.
 * Four jets cross the sky, their trails turn the screen white, the seal appears, then flies home and
 * becomes the header's seal while the page shows around it. Plain 2D canvas, no libraries, no sound.
 *
 * index.html owns the other half: a small script in <head> that decides, before anything is painted,
 * whether the film plays (once per browser tab; never for reduced motion or a link to a section), and
 * that takes the cover away by itself if this file is late. It sets html[data-opening]:
 *   wait  the cover is up and this file has not started yet
 *   play  the film is drawing
 *   land  the seal is flying home; the page shows and can be used
 *   skip  the cover is fading out early
 *   none  nothing covers the page
 * Whatever goes wrong here, the visitor ends up on the page.
 */
(function (global) {
  'use strict';
  var root = document.documentElement;
  var SEEN = 'vub:opening:v1';                    // also used by the script in index.html
  var WHITE = 3.6;                                // the seal is first drawn here, on white
  var B = 5.0, FLY = 1.0, PAGE = 0.4, END = 1.6;  // film length, then flight, cover starts to clear, all done
  var FADE = 300;                                 // ms; index.html uses the same time
  var LATEST = 9000;                              // ms; if the last frame never comes, the page shows anyway

  function clamp(x, a, b) { return x < a ? a : x > b ? b : x; }
  function seg(t, a, b) { return clamp((t - a) / (b - a), 0, 1); }
  function eio(p) { return p < .5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2; }
  function eo(p) { return 1 - Math.pow(1 - p, 3); }
  function esine(p) { return -(Math.cos(Math.PI * p) - 1) / 2; }
  function lerp(a, b, p) { return a + (b - a) * p; }

  /* ── the film ── */
  var OFF = [[0, 0], [-1.35, -1.15], [-1.35, 1.15], [-2.7, 0]];
  var JET = [[.5, 0], [.34, .035], [.1, .055], [-.12, .4], [-.22, .42], [-.2, .1], [-.33, .075], [-.44, .2], [-.5, .21], [-.48, .045], [-.52, .03]];

  function geo(W, H) {
    var a = [-W * .12, H * 1.12], b = [W * 1.18, -H * .3];
    return { J: Math.max(26, Math.min(W, H) * .085), a: a, b: b, ang: Math.atan2(b[1] - a[1], b[0] - a[0]), diag: Math.hypot(W, H) };
  }
  function jetPos(g, u, off) {
    var c = Math.cos(g.ang), s = Math.sin(g.ang);
    return [lerp(g.a[0], g.b[0], u) + (off[0] * c - off[1] * s) * g.J, lerp(g.a[1], g.b[1], u) + (off[0] * s + off[1] * c) * g.J];
  }
  function jet(ctx, x, y, ang, J) {
    var i;
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(J, J); ctx.beginPath();
    ctx.moveTo(JET[0][0], JET[0][1]);
    for (i = 1; i < JET.length; i++) ctx.lineTo(JET[i][0], JET[i][1]);
    for (i = JET.length - 1; i >= 1; i--) ctx.lineTo(JET[i][0], -JET[i][1]);
    ctx.closePath(); ctx.fillStyle = '#0A3161'; ctx.fill(); ctx.restore();
  }
  function sealStart(W, H) { return { cx: W / 2, cy: H / 2, D: Math.min(W * .62, H * .6) }; }

  /** Everything before the seal leaves for the header. */
  function drawFilm(ctx, t, W, H, badge) {
    var sky = ctx.createLinearGradient(0, 0, 0, H);
    sky.addColorStop(0, '#2C5AA0'); sky.addColorStop(.55, '#6F95CC'); sky.addColorStop(1, '#C9D9EE');
    ctx.fillStyle = sky; ctx.fillRect(0, 0, W, H);

    var g = geo(W, H), u = lerp(-.02, 1.05, seg(t, .15, 3.0)), spread = eio(seg(t, 2.2, 3.55));
    ctx.save(); ctx.lineCap = 'round';
    OFF.forEach(function (off) {
      var a = jetPos(g, -.05, off), b = jetPos(g, u, [off[0] - .52, off[1]]);
      var w = g.J * (.07 + .05 * t) + spread * g.diag * .42;
      for (var k = 0; k < 3; k++) {
        ctx.strokeStyle = 'rgba(255,255,255,' + [.22, .35, .85][k] * (1 - .2 * spread) + ')';
        ctx.lineWidth = w * [2.6, 1.7, 1][k];
        ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke();
      }
    });
    ctx.restore();
    if (u < 1.05) OFF.forEach(function (off) { var p = jetPos(g, u, off); jet(ctx, p[0], p[1], g.ang, g.J); });

    var white = eio(seg(t, 2.6, 3.7));
    if (white > 0) { ctx.fillStyle = 'rgba(255,255,255,' + white + ')'; ctx.fillRect(0, 0, W, H); }
    var s = sealStart(W, H), shown = eo(seg(t, WHITE, 4.4)), D = s.D * lerp(.96, 1, shown);
    if (shown > 0) { ctx.save(); ctx.globalAlpha = shown; ctx.drawImage(badge, s.cx - D / 2, s.cy - D / 2, D, D); ctx.restore(); }
  }

  /** The seal flies home. Its size shrinks by ratio and its place follows its size, so it glides in a straight line. */
  function drawLanding(ctx, t, W, H, badge, seal, home) {
    var p = seg(t, B, B + FLY), cover = 1 - eio(seg(t, B + PAGE, B + END)), a = sealStart(W, H);
    if (cover > 0) { ctx.save(); ctx.globalAlpha = cover; ctx.fillStyle = '#fff'; ctx.fillRect(0, 0, W, H); ctx.restore(); }
    var D = a.D * Math.pow(home.D / a.D, eio(p)), k = (a.D - D) / ((a.D - home.D) || 1);
    var x = lerp(a.cx, home.cx, k) - D / 2, y = lerp(a.cy, home.cy, k) - D / 2, q = esine(seg(p, .6, 1));
    ctx.save();
    if (q < 1) { ctx.globalAlpha = 1 - q; ctx.drawImage(badge, x, y, D, D); }
    if (q > 0) {
      ctx.globalAlpha = q; ctx.shadowColor = 'rgba(0,0,0,.5)'; ctx.shadowBlur = 3; ctx.shadowOffsetY = 1;
      ctx.drawImage(seal, x, y, D, D);
    }
    ctx.restore();
  }

  /* ── showing it ── */
  function loaded(img) { return !!img && img.complete && img.naturalWidth > 0; }

  function show() {
    if (root.getAttribute('data-opening') !== 'wait') return;
    var box = document.querySelector('.vub-opening');
    var seal = document.querySelector('.vub-appbar img.seal'), name = document.querySelector('.vub-appbar a.home > span');
    var canvas = box && box.querySelector('canvas'), skip = box && box.querySelector('button');
    var ctx = canvas && canvas.getContext && canvas.getContext('2d');
    var badge = global.vubOpeningSeal;            // already on its way: index.html asked for it first
    var from = { w: global.innerWidth, h: global.innerHeight };
    var t = 0, last = 0, raf = 0, latest = 0, over = false, ears = [];

    function on(target, kind, run) { target.addEventListener(kind, run, { passive: true }); ears.push([target, kind, run]); }
    function state(v) {
      if (v) root.setAttribute('data-opening', v); else root.removeAttribute('data-opening');
      if (v !== 'play') global.dispatchEvent(new Event('vub-opening-over'));
    }
    function clear() {
      if (box) box.remove();
      if (name) name.style.opacity = '';
      state('');
    }
    function finish(early) {
      if (over) return;
      over = true;
      cancelAnimationFrame(raf); clearTimeout(latest);
      ears.forEach(function (e) { e[0].removeEventListener(e[1], e[2]); });
      if (name) name.style.opacity = '';
      if (early) { state('skip'); setTimeout(clear, FADE); } else clear();
    }
    // Once the seal is on its way home the page already shows and works. The last second looks after itself.
    function leave() { if (root.getAttribute('data-opening') !== 'land') finish(true); }

    if (!ctx || !seal || !badge) { finish(true); return; }
    state('play');
    try { sessionStorage.setItem(SEEN, '1'); } catch (e) {}
    // shell.js put its own link first. While the cover is up, Skip comes first for the keyboard.
    var held = document.activeElement === skip;
    document.body.insertBefore(box, document.body.firstChild);
    if (held) skip.focus();

    function draw() {
      var W = box.clientWidth, H = box.clientHeight, dpr = Math.min(2, global.devicePixelRatio || 1);
      var cw = Math.round(W * dpr), ch = Math.round(H * dpr);
      if (canvas.width !== cw || canvas.height !== ch) { canvas.width = cw; canvas.height = ch; }
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.clearRect(0, 0, W, H); ctx.imageSmoothingQuality = 'high';
      if (t < B) { drawFilm(ctx, t, W, H, badge); return; }
      var r = seal.getBoundingClientRect();
      drawLanding(ctx, t, W, H, badge, seal, { cx: r.left + r.width / 2, cy: r.top + r.height / 2, D: r.height });
      name.style.opacity = String(eio(seg(t, B + PAGE, B + END)));
      if (root.getAttribute('data-opening') === 'play') state('land');
    }
    function frame(now) {
      if (over) return;
      // A hidden tab gets no frames, so the film waits there. A slow moment slows it rather than skipping ahead.
      t += last ? Math.min((now - last) / 1000, .1) : 0;
      last = now;
      if (t >= B + END) { finish(false); return; }
      // No seal to show, or no seal to become: give the visitor the page instead.
      if ((t >= WHITE && !loaded(badge)) || (t >= B && !loaded(seal))) { finish(true); return; }
      try { draw(); } catch (e) { finish(true); return; }
      raf = requestAnimationFrame(frame);
    }
    function watch() {
      clearTimeout(latest);
      if (!document.hidden) latest = setTimeout(function () { finish(true); }, LATEST);
    }

    on(skip, 'click', leave);
    // Any key means "get on with it", except Tab, which reaches Skip first, and browser shortcuts.
    on(global, 'keydown', function (e) {
      if (e.key === 'Escape' || (!/^(Tab|Shift|Control|Alt|Meta)$/.test(e.key) && !e.metaKey && !e.ctrlKey && !e.altKey && e.target !== skip)) leave();
    });
    on(document, 'focusin', function (e) { if (!box.contains(e.target)) leave(); });
    ['wheel', 'touchmove', 'scroll'].forEach(function (kind) { on(global, kind, leave); });
    // A phone's address bar changes the height a little on its own. Turning the phone moves the header.
    on(global, 'resize', function () {
      if (global.innerWidth !== from.w || Math.abs(global.innerHeight - from.h) > 140) finish(root.getAttribute('data-opening') !== 'land');
    });
    on(global, 'pagehide', function () { finish(false); });   // coming back never finds half a film
    on(document, 'visibilitychange', watch);
    watch();
    raf = requestAnimationFrame(frame);
  }

  show();
})(window);
