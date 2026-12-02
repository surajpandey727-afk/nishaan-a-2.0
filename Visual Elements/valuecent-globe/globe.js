// <nsh-globe> — revolving wireframe globe with India-origin corridors (Valuecent case visual).
// Attributes: speed (deg/s, default 9), line-opacity (0–1, default .42), bg (css colour, default #3E000C), ink (default #F7EFEC), tilt (deg, default 18)
(function () {
  if (customElements.get('nsh-globe')) return;
  const D = Math.PI / 180;
  const ORIGIN = { n: 'Mumbai', lat: 19.07, lon: 72.88 };
  const DEST = [
    { n: 'London', lat: 51.5, lon: -0.13 },
    { n: 'Amsterdam', lat: 52.37, lon: 4.9 },
    { n: 'New York', lat: 40.7, lon: -74.0 },
    { n: 'Dubai', lat: 25.2, lon: 55.27 },
  ];
  const vec = (lat, lon) => [Math.cos(lat * D) * Math.sin(lon * D), Math.sin(lat * D), Math.cos(lat * D) * Math.cos(lon * D)];
  const slerp = (a, b, t) => {
    const dot = Math.max(-1, Math.min(1, a[0] * b[0] + a[1] * b[1] + a[2] * b[2])), w = Math.acos(dot), s = Math.sin(w) || 1;
    const k1 = Math.sin((1 - t) * w) / s, k2 = Math.sin(t * w) / s;
    return [a[0] * k1 + b[0] * k2, a[1] * k1 + b[1] * k2, a[2] * k1 + b[2] * k2];
  };
  const rgba = (hex, a) => { const n = parseInt(hex.replace('#', ''), 16); return `rgba(${n >> 16 & 255},${n >> 8 & 255},${n & 255},${a})`; };

  class NshGlobe extends HTMLElement {
    connectedCallback() {
      this.style.display = 'block'; this.style.position = this.style.position || 'relative';
      if (!this.style.width) this.style.width = '100%';
      if (!this.style.height) this.style.height = '100%';
      this.c = document.createElement('canvas');
      this.c.setAttribute('aria-hidden', 'true');
      this.c.style.cssText = 'position:absolute;inset:0;width:100%;height:100%;display:block';
      this.appendChild(this.c);
      this.ctx = this.c.getContext('2d');
      this.reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
      this.arcs = DEST.map(d => { const a = vec(ORIGIN.lat, ORIGIN.lon), b = vec(d.lat, d.lon); const ang = Math.acos(a[0] * b[0] + a[1] * b[1] + a[2] * b[2]); const pts = []; for (let i = 0; i <= 64; i++) { const t = i / 64, p = slerp(a, b, t), h = 1 + Math.sin(Math.PI * t) * (0.06 + ang * 0.11); pts.push([p[0] * h, p[1] * h, p[2] * h]); } return { d, pts }; });
      this.t0 = performance.now();
      this.ro = new ResizeObserver(() => this.size()); this.ro.observe(this);
      this.io = new IntersectionObserver(([e]) => { this.vis = e.isIntersecting; if (this.vis) this.loop(); }, { threshold: 0 }); this.io.observe(this);
      this.size();
    }
    disconnectedCallback() { this.ro && this.ro.disconnect(); this.io && this.io.disconnect(); cancelAnimationFrame(this.raf); this.raf = 0; }
    size() { const r = this.getBoundingClientRect(), dpr = Math.min(devicePixelRatio || 1, 2); this.W = r.width; this.H = r.height; this.c.width = Math.max(1, r.width * dpr); this.c.height = Math.max(1, r.height * dpr); this.ctx.setTransform(dpr, 0, 0, dpr, 0, 0); this.draw(performance.now()); }
    loop() { if (this.raf || this.reduce) return; const f = (now) => { this.draw(now); this.raf = this.vis ? requestAnimationFrame(f) : 0; }; this.raf = requestAnimationFrame(f); }
    num(k, d) { const v = parseFloat(this.getAttribute(k)); return Number.isFinite(v) ? v : d; }
    draw(now) {
      const ctx = this.ctx, W = this.W, H = this.H; if (!W || !H) return;
      const bg = this.getAttribute('bg') || '#3E000C', ink = this.getAttribute('ink') || '#F7EFEC';
      const lo = this.num('line-opacity', 0.42), speed = this.num('speed', 9), tilt = this.num('tilt', 18) * D;
      const el = (now - this.t0) / 1000;
      const rot = (-ORIGIN.lon - 25 + (this.reduce ? 0 : el * speed)) * D;
      const R = Math.min(W, H) * 0.42, cx = W / 2, cy = H / 2;
      const cr = Math.cos(rot), sr = Math.sin(rot), ct = Math.cos(tilt), st = Math.sin(tilt);
      const P = (v) => { const x = v[0] * cr + v[2] * sr, z0 = -v[0] * sr + v[2] * cr, y = v[1] * ct - z0 * st, z = v[1] * st + z0 * ct; return [cx + x * R, cy - y * R, z, Math.hypot(x, y)]; };
      ctx.fillStyle = bg; ctx.fillRect(0, 0, W, H);
      const g = ctx.createRadialGradient(cx - R * 0.3, cy - R * 0.35, R * 0.1, cx, cy, R * 1.05);
      g.addColorStop(0, rgba(ink, 0.10)); g.addColorStop(1, rgba(ink, 0.02));
      ctx.fillStyle = g; ctx.beginPath(); ctx.arc(cx, cy, R, 0, 6.2832); ctx.fill();
      const line = (pts, front, back, wf, wb) => {
        for (let pass = 0; pass < 2; pass++) {
          ctx.beginPath(); let pen = false;
          for (const v of pts) { const p = P(v), vis = p[2] > 0 || p[3] > 1.0001; if ((pass === 1) === vis) { pen ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]); pen = true; } else pen = false; }
          ctx.strokeStyle = pass ? front : back; ctx.lineWidth = pass ? wf : wb; ctx.stroke();
        }
      };
      const front = rgba(ink, lo), back = rgba(ink, lo * 0.22);
      for (let lon = -180; lon < 180; lon += 15) { const pts = []; for (let lat = -90; lat <= 90; lat += 3) pts.push(vec(lat, lon)); line(pts, front, back, 0.8, 0.6); }
      for (let lat = -75; lat <= 75; lat += 15) { const pts = []; for (let lon = -180; lon <= 180; lon += 3) pts.push(vec(lat, lon)); line(pts, front, back, lat === 0 ? 1.1 : 0.8, 0.6); }
      ctx.strokeStyle = rgba(ink, Math.min(1, lo * 1.5)); ctx.lineWidth = 1.2; ctx.beginPath(); ctx.arc(cx, cy, R, 0, 6.2832); ctx.stroke();
      ctx.save(); ctx.shadowColor = rgba(ink, 0.9); ctx.shadowBlur = 10;
      this.arcs.forEach((a, i) => {
        line(a.pts, rgba(ink, 0.95), rgba(ink, 0.18), 1.6, 1);
        const t = this.reduce ? 0.6 : ((el * 0.32 + i * 0.27) % 1), k = Math.min(64, Math.floor(t * 64)), p = P(a.pts[k]);
        if (p[2] > 0 || p[3] > 1) { ctx.fillStyle = ink; ctx.beginPath(); ctx.arc(p[0], p[1], 2.6, 0, 6.2832); ctx.fill(); }
        const e = P(a.pts[64]); if (e[2] > 0) { ctx.fillStyle = ink; ctx.beginPath(); ctx.arc(e[0], e[1], 3.4, 0, 6.2832); ctx.fill(); }
      });
      const o = P(vec(ORIGIN.lat, ORIGIN.lon));
      if (o[2] > 0) { const pulse = this.reduce ? 0 : (el % 1.8) / 1.8; ctx.fillStyle = ink; ctx.beginPath(); ctx.arc(o[0], o[1], 5.5, 0, 6.2832); ctx.fill(); ctx.shadowBlur = 0; ctx.strokeStyle = rgba(ink, 0.7 * (1 - pulse)); ctx.lineWidth = 1.2; ctx.beginPath(); ctx.arc(o[0], o[1], 6 + pulse * 22, 0, 6.2832); ctx.stroke(); }
      ctx.restore();
    }
  }
  customElements.define('nsh-globe', NshGlobe);
})();
