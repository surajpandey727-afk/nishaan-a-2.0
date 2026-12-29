/* Valuecent live globe: a dotted Earth turning slowly, with corridors arcing out of India to the
   firm's offices (UK, Netherlands, US, UAE) and lighter routes launching to markets worldwide.
   Mounted by the site on every canvas[data-globe] (the case hero and Valuecent's client thumbnails),
   over the still case-valuecent-hero.jpg, which shares every constant below
   (assets/illustrations/build_valuecent.py) so the canvas fades in without a jump. Not mounted under reduced motion: the still stays.
   Pauses off screen and in background tabs. Land: Natural Earth 1:110m (public domain). */
(function () {
  'use strict';
  var W = 2400, H = 1050, CX = 1200, CY = 540, R = 372;
  var PHI0 = 20, LAM0 = 22, STEP = 1.25, LAT_MAX = 83, SPEED = 5;   // degrees, degrees/second
  var INDIA = [21.0, 78.5];
  var OFFICES = [[51.51, -0.13], [52.37, 4.90], [40.71, -74.01], [25.20, 55.27]];
  var STILL_WORLD = [[1.35, 103.82], [-33.87, 151.21], [-26.20, 28.05], [43.65, -79.38]];
  var WORLD = STILL_WORLD.concat([[35.68, 139.69], [-23.55, -46.63], [-1.29, 36.82], [22.32, 114.17],
    [50.11, 8.68], [24.71, 46.68], [37.57, 126.98], [19.43, -99.13], [6.52, 3.38], [-37.81, 144.96]]);
  var LAND = /*LAND*/'a.1,d.2|a.9|b.1,d.9,u.1,10.1|d.3,h.7,t.1,15.1|b.1,g.1,i.9,w.1|b.1,f.1,h.2,k.9,19.1,1g.1|d.2,h.3,o.8,1b.2,1i.5,1r.2|c.1,r.7,1f.1,1m.5|d.2,i.1,k.4,t.8,1i.1,1p.b|e.5,k.6,v.8,1m.1,1q.f,28.3|5.3,i.3,m.1,o.6,x.8,1i.2,1u.1,1w.n|5.7,d.4,i.4,n.2,r.1,t.3,11.7,1k.5,1w.1,1y.w|0.1,4.f,m.1,o.5,w.2,12.6,1n.7,1v.1,1x.13|0.3,6.p,y.3,14.6,1p.9,1z.17|0.3,4.r,z.2,12.1,16.4,1g.3,1r.4,1w.3,21.1a|7.p,x.1,z.1,11.3,18.4,1j.2,1u.4,1z.1h|6.q,14.2,1b.3,1w.4,21.1m|5.s,13.2,1d.3,1y.5,24.1h,3m.4|6.s,14.4,1h.1,21.5,28.1g,3r.3|7.4,h.i,16.3,1b.1,24.5,2b.1e,3r.2,3v.1|a.1,k.h,18.6,22.1,29.3,2f.1d,40.1|9.1,l.j,19.7,24.2,2b.3,2g.1g,43.4|8.1,m.l,1a.8,27.2,2d.3,2j.1g,48.3|n.n,1b.a,28.1,2a.2,2g.1,2j.1l,46.1,4d.2|o.n,1d.b,2a.5,2h.1t,4h.2|q.n,1e.b,2c.1,2e.4,2j.1x,4m.1|q.z,1q.1,2h.1,2k.1z,4k.1|s.1,u.s,1p.1,1s.2,2l.22,4o.1|u.w,1t.3,2m.25|v.x,2p.t,3k.1a,4w.1|v.10,2s.8,31.9,3b.2,3e.6,3n.1b|w.w,1t.1,2u.8,34.7,3h.5,3o.1d,54.1|x.v,2s.7,34.2,38.6,3l.4,3s.1c,58.2|x.x,2u.7,37.2,3b.5,3j.2,3o.5,3w.19,5b.1|y.u,2w.6,3a.6,3h.1,3j.d,3y.15,54.4,5f.1|z.u,2y.5,3d.1,3g.2,3k.e,40.15,59.1,5i.1|10.t,30.5,3d.3,3j.2,3m.e,43.15,5c.3,5l.1|11.u,33.3,39.6,3p.1p,5g.3,5n.3|12.u,35.1,38.8,3o.1,3w.1j,5j.2,5n.5|14.s,36.c,3z.1k,5q.3|16.q,37.e,41.1l,5s.3|17.o,38.h,3s.4,42.1n,5v.1|18.1,1a.m,39.2j|19.1,1b.c,1q.1,1w.1,3a.15,4h.1e|1a.1,1d.a,1x.1,3a.w,48.9,4j.1d|1c.1,1e.9,1y.1,20.1,3b.y,4a.a,4n.1,4p.19|1d.1,1f.9,1z.1,3b.10,4d.9,4q.1,4t.17|1e.1,1h.7,3c.11,4f.a,4r.2,51.11|1f.1,1i.7,1z.2,3c.13,4h.f,53.z,65.1|1j.6,22.2,3d.14,4i.g,55.e,5m.f|1k.6,1v.3,25.2,3f.14,4l.e,5a.a,5o.b,61.1|i.1,1l.6,1v.3,29.3,3g.14,4n.d,5b.9,5r.9,62.2|1n.b,26.1,2a.1,2e.1,3h.15,4p.b,5d.8,5t.9,6d.1|1p.9,3h.17,4r.8,5e.7,5u.2,5x.7,6e.2|1v.7,3i.18,4s.7,5g.5,5y.9,6g.1|1w.7,3i.1a,4t.4,5h.5,5z.9,6h.2|20.3,3j.1d,5j.4,61.9|21.2,2c.1,3k.1a,50.1,5k.4,62.1,66.5|22.2,2a.8,2j.1,2l.1,3m.1a,4x.5,5l.3,63.1,67.3,6j.1,6l.2|24.1,27.1,2a.3,2e.8,3n.1f,5m.2,5p.1,69.1,6p.1|26.1,28.g,3o.1e,5q.1,65.1,6n.4|29.g,3q.1c,5q.2,66.2,6q.1|2a.j,3s.7,44.y,67.3,6k.2|2a.k,47.v,64.2,68.2,6i.4|2a.l,48.t,66.2,69.2,6i.4|29.n,48.s,67.4,6h.5|28.o,47.s,67.4,6f.7,6o.4,6u.1|28.p,47.r,68.3,6f.7,6q.1,6u.1,6x.2|27.t,47.q,69.3,6g.5,6n.2,6y.1,72.1|28.x,48.o,69.4,6j.2,6n.1,6p.1,6t.3,6y.8,7d.1|27.z,49.m,6a.2,6o.2,70.7,7c.2|27.10,49.l,6b.1,72.6,7a.2|27.10,49.l,6b.5,71.7|28.z,49.l,6f.3,6n.1,70.4,76.2|28.y,48.l,6k.1,6o.1,76.2,7g.1|28.x,48.l,71.1|29.v,48.l,6t.3,70.1|29.t,46.m,4y.1,6p.5,6y.2|29.s,45.m,4x.1,6l.2,6o.5,6x.3|29.s,44.l,4u.3,6i.a,6v.3|2a.q,42.l,4r.4,6f.d,6t.4|2b.o,42.j,4r.4,6e.i,7k.1|2b.n,41.h,4p.3,6b.k|2a.m,40.h,4n.4,66.o,75.1|29.m,40.g,4m.3,62.q|29.j,3z.g,4l.3,60.s|28.h,3y.e,4j.2,5y.s|27.g,3w.d,5w.s|26.g,3v.d,5u.s|25.g,3u.c,5s.r|24.f,3t.a,5q.q|23.e,3s.9,5n.q|22.d,3q.8,5k.9,5w.e|21.c,3p.6,5i.6,5v.b|1z.9,29.2,3n.1,5f.2,5u.8|1y.a,5r.8|1w.b,5o.7,6a.1|1v.a,5m.4,67.2|1u.7,62.2|1s.7,5x.1,5z.1|1r.5,5d.2,5t.1|1q.5,5a.1,5o.2|1o.5,5i.2|1n.4,5e.2|1m.4|1k.5|1i.4,3l.1|1h.3|1g.3,1m.2|1f.2|1e.3||'/*END LAND*/;

  var D = Math.PI / 180;
  function vec(lat, lon, h) {
    h = h || 1; var p = lat * D, l = lon * D;
    return [Math.cos(p) * Math.sin(l) * h, Math.sin(p) * h, Math.cos(p) * Math.cos(l) * h];
  }
  function arcPts(a, b) {
    var va = vec(a[0], a[1]), vb = vec(b[0], b[1]);
    var th = Math.acos(Math.max(-1, Math.min(1, va[0] * vb[0] + va[1] * vb[1] + va[2] * vb[2])));
    var k = 0.07 + 0.26 * th / Math.PI, out = [], n = 96;
    for (var i = 0; i <= n; i++) {
      var s = i / n, f1 = Math.sin((1 - s) * th) / Math.sin(th), f2 = Math.sin(s * th) / Math.sin(th);
      var h = 1 + k * Math.sin(Math.PI * s);
      out.push([(f1 * va[0] + f2 * vb[0]) * h, (f1 * va[1] + f2 * vb[1]) * h, (f1 * va[2] + f2 * vb[2]) * h]);
    }
    return out;
  }
  function landVecs() {
    var rows = LAND.split('|'), out = [];
    for (var i = 0; i < rows.length; i++) {
      if (!rows[i]) continue;
      var lat = LAT_MAX - i * STEP, n = Math.max(1, Math.round(360 * Math.cos(lat * D) / STEP));
      var runs = rows[i].split(',');
      for (var r = 0; r < runs.length; r++) {
        var p = runs[r].split('.'), j0 = parseInt(p[0], 36), len = parseInt(p[1], 36);
        for (var j = j0; j < j0 + len; j++) out.push(vec(lat, -180 + (j + 0.5) * 360 / n));
      }
    }
    return out;
  }

  function mount(canvas) {
    if (canvas._globeOn) return; canvas._globeOn = true;
    var ctx = canvas.getContext('2d'); if (!ctx) return;
    var land = landVecs();
    var corridors = OFFICES.map(function (o) { return arcPts(INDIA, o); });
    var worldArcs = WORLD.map(function (w) { return arcPts(INDIA, w); });
    var launches = [0, 1, 2, 3].map(function (i) { return { i: i, age: 1.6 + 1.2 + i * 0.35 }; });   // start held, like the still
    var c0, s0, c1, s1;                              // rotation terms for this frame
    function setRot(lam0) { c0 = Math.cos(lam0 * D); s0 = Math.sin(lam0 * D); c1 = Math.cos(PHI0 * D); s1 = Math.sin(PHI0 * D); }
    function rot(v, o) {
      var x1 = v[0] * c0 - v[2] * s0, z1 = v[0] * s0 + v[2] * c0;
      o[0] = CX + R * x1; o[1] = CY - R * (v[1] * c1 - z1 * s1); o[2] = v[1] * s1 + z1 * c1; o[3] = x1 * x1 + Math.pow(v[1] * c1 - z1 * s1, 2);
      return o;
    }
    var P = [0, 0, 0, 0];
    function vis(p) { return p[2] > 0 || p[3] > 1; }

    var w = 0, h = 0, dpr = 1, k = 1, ox = 0, oy = 0;
    function size() {
      var b = canvas.getBoundingClientRect(); dpr = Math.min(window.devicePixelRatio || 1, 2);
      w = Math.max(1, b.width); h = Math.max(1, b.height);
      canvas.width = Math.round(w * dpr); canvas.height = Math.round(h * dpr);
      k = Math.max(w / W, h / H); ox = (w - W * k) / 2; oy = (h - H * k) / 2;     // object-fit: cover, centred
    }

    function polyline(pts, from, to, width, style) {
      ctx.lineWidth = width; ctx.strokeStyle = style; ctx.beginPath();
      var on = false, n = pts.length - 1, a = Math.max(0, Math.floor(from * n)), b = Math.min(n, Math.ceil(to * n));
      for (var i = a; i <= b; i++) {
        rot(pts[i], P);
        if (vis(P)) { if (on) ctx.lineTo(P[0], P[1]); else { ctx.moveTo(P[0], P[1]); on = true; } } else on = false;
      }
      ctx.stroke();
    }
    function at(pts, s) { return rot(pts[Math.round(s * (pts.length - 1))], [0, 0, 0, 0]); }
    function dot(x, y, r, style) { ctx.fillStyle = style; ctx.beginPath(); ctx.arc(x, y, r, 0, 6.2832); ctx.fill(); }
    function ring(x, y, r, wd, style) { ctx.lineWidth = wd; ctx.strokeStyle = style; ctx.beginPath(); ctx.arc(x, y, r, 0, 6.2832); ctx.stroke(); }

    var bg, atm, body, buckets = [];
    function paints() {
      bg = ctx.createLinearGradient(0, 0, 0, H);
      bg.addColorStop(0, '#00193C'); bg.addColorStop(0.6, '#06306E'); bg.addColorStop(1, '#1072FF');
      atm = ctx.createRadialGradient(CX, CY, R, CX, CY, R * 1.24);
      [[0, .45], [.25, .253], [.5, .113], [.75, .028], [1, 0]].forEach(function (s) { atm.addColorStop(s[0], 'rgba(60,150,255,' + s[1] + ')'); });
      body = ctx.createRadialGradient(CX - 0.35 * R, CY - 0.4 * R, 0, CX - 0.35 * R, CY - 0.4 * R, 1.5 * R);
      body.addColorStop(0, 'rgba(16,114,255,0.68)'); body.addColorStop(1, 'rgba(0,20,52,0.86)');
    }

    function frame(t) {
      var lam0 = LAM0 + SPEED * t; setRot(lam0);
      ctx.setTransform(dpr * k, 0, 0, dpr * k, dpr * ox, dpr * oy);
      ctx.fillStyle = bg; ctx.fillRect(-W, -H, W * 3, H * 3);
      ctx.fillStyle = atm; ctx.beginPath(); ctx.arc(CX, CY, R * 1.24, 0, 6.2832); ctx.fill();
      ctx.fillStyle = body; ctx.beginPath(); ctx.arc(CX, CY, R, 0, 6.2832); ctx.fill();

      var ip = rot(vec(INDIA[0], INDIA[1]), [0, 0, 0, 0]);
      if (ip[2] > 0) {
        var hl = ctx.createRadialGradient(ip[0], ip[1], 0, ip[0], ip[1], 140), a = Math.min(1, ip[2] * 2.5);
        hl.addColorStop(0, 'rgba(120,180,255,' + .55 * a + ')'); hl.addColorStop(.33, 'rgba(120,180,255,' + .33 * a + ')');
        hl.addColorStop(.66, 'rgba(120,180,255,' + .074 * a + ')'); hl.addColorStop(1, 'rgba(120,180,255,0)');
        ctx.fillStyle = hl; ctx.fillRect(ip[0] - 140, ip[1] - 140, 280, 280);
      }

      // land: back hemisphere faint, front by depth in 8 bands
      for (var b = 0; b < 9; b++) buckets[b] = [];
      for (var i = 0; i < land.length; i++) {
        rot(land[i], P);
        if (P[2] > 0) buckets[Math.min(7, (P[2] * 8) | 0)].push(P[0], P[1]); else buckets[8].push(P[0], P[1]);
      }
      for (b = 0; b < 9; b++) {
        var L = buckets[b], r = b === 8 ? 1.5 : 1.9;
        ctx.fillStyle = b === 8 ? 'rgba(205,225,255,0.07)' : 'rgba(205,225,255,' + (0.3 + 0.62 * (b + 0.5) / 8).toFixed(3) + ')';
        ctx.beginPath();
        for (var j = 0; j < L.length; j += 2) { ctx.moveTo(L[j] + r, L[j + 1]); ctx.arc(L[j], L[j + 1], r, 0, 6.2832); }
        ctx.fill();
      }
      ring(CX, CY, R, 1.6, 'rgba(170,210,255,0.55)');

      ctx.lineCap = 'round'; ctx.lineJoin = 'round';
      ctx.shadowColor = 'rgba(200,225,255,0.7)'; ctx.shadowBlur = 10 * k * dpr;

      // worldwide routes: launch, hold, fade
      for (i = launches.length - 1; i >= 0; i--) {
        var ln = launches[i], grow = Math.min(1, ln.age / 1.6), fade = ln.age < 3.8 ? 1 : Math.max(0, 1 - (ln.age - 3.8));
        if (fade <= 0) { launches.splice(i, 1); continue; }
        polyline(worldArcs[ln.i], 0, grow, 1.4, 'rgba(240,247,255,' + (0.41 * fade).toFixed(3) + ')');
        if (grow >= 1) { var e = at(worldArcs[ln.i], 1); if (e[2] > 0) dot(e[0], e[1], 3.5, 'rgba(225,238,255,' + (0.75 * fade).toFixed(3) + ')'); }
      }
      // office corridors, with a pulse running out of India along each
      for (i = 0; i < corridors.length; i++) {
        polyline(corridors[i], 0, 1, 2.3, 'rgba(240,247,255,0.92)');
        var u = ((t - i * 0.9) / 3.6) % 1; if (u < 0) u += 1;
        if (u < 0.7) {
          var s = u / 0.7, s2 = s * s * (3 - 2 * s);
          polyline(corridors[i], Math.max(0, s2 - 0.1), s2, 3.4, 'rgba(255,255,255,0.95)');
          var hp = at(corridors[i], s2); if (vis(hp)) dot(hp[0], hp[1], 4.2, '#fff');
        }
        var op = at(corridors[i], 1);
        if (op[2] > 0) {
          dot(op[0], op[1], 5.5, '#fff'); ring(op[0], op[1], 13, 1.4, 'rgba(255,255,255,0.47)');
          if (u >= 0.7 && u < 0.95) { var q = (u - 0.7) / 0.25; ring(op[0], op[1], 13 + 22 * q, 1.4, 'rgba(255,255,255,' + (0.5 * (1 - q)).toFixed(3) + ')'); }
        }
      }
      if (ip[2] > 0) {
        dot(ip[0], ip[1], 9.5, '#fff'); ring(ip[0], ip[1], 23, 1.8, 'rgba(255,255,255,0.63)');
        var v = (t / 3.6) % 1; ring(ip[0], ip[1], 23 + 34 * v, 1.4, 'rgba(255,255,255,' + (0.45 * (1 - v)).toFixed(3) + ')');
      }
      ctx.shadowBlur = 0;
      return ip[2];
    }

    var RAMP = 0.6, shown = 0;                       // seconds to ease from standing (matching the still) to full speed
    var t = 0, last = 0, raf = 0, onScreen = true, started = false, nextLaunch = 1.2;
    var host = canvas.parentElement;
    function tick(now) {
      raf = 0;
      if (!canvas.isConnected) return stop();
      var dt = last ? Math.min(0.05, (now - last) / 1000) : 0; last = now;
      if (!started) {
        var fs = host && host.getAttribute('data-form-state');
        if (fs === 'wait' || fs === 'run') return loop();   // until the last grain lands
        if (fs === 'melt') canvas.style.transition = 'none';   // the grains cover it: be there at once, turning as they clear
        started = true; dt = 0;
      }
      shown += dt; var go = Math.min(1, shown / RAMP); dt *= go * go * (3 - 2 * go);   // hardly moves while the still clears, so it never shows double
      t += dt;
      for (var i = 0; i < launches.length; i++) launches[i].age += dt;
      var iz;
      try { iz = frame(t); canvas.style.opacity = '1'; } catch (e) { canvas.style.opacity = '0'; return stop(); }   // never cover the still with a bad frame
      nextLaunch -= dt;
      if (nextLaunch <= 0 && iz > 0.1 && launches.length < 5) {
        var busy = launches.map(function (l) { return l.i; }), free = [];
        for (i = 0; i < WORLD.length; i++) if (busy.indexOf(i) < 0) free.push(i);
        launches.push({ i: free[(Math.random() * free.length) | 0], age: 0 });
        nextLaunch = 0.9 + Math.random() * 0.8;
      }
      loop();
    }
    function loop() { if (!raf && onScreen && !document.hidden) raf = requestAnimationFrame(tick); }
    function pause() { if (raf) cancelAnimationFrame(raf); raf = 0; last = 0; }
    var io = window.IntersectionObserver ? new IntersectionObserver(function (es) { onScreen = es[es.length - 1].isIntersecting; if (onScreen) loop(); else pause(); }) : null;
    var ro = window.ResizeObserver ? new ResizeObserver(function () { size(); if (started) frame(t); }) : null;
    function onVis() { if (document.hidden) pause(); else loop(); }
    function stop() { pause(); if (io) io.disconnect(); if (ro) ro.disconnect(); document.removeEventListener('visibilitychange', onVis); canvas._globeOn = false; }
    size(); paints();
    if (io) io.observe(canvas); if (ro) ro.observe(canvas);
    document.addEventListener('visibilitychange', onVis);
    loop();
  }

  window.NAGlobe = { mount: mount };
})();
