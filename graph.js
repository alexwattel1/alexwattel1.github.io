/* Hailp — graphe de la mémoire (notes reliées d'un vault de démonstration) */
window.HailpGraph = function(canvas){
  var G = window.GRAPH, N = G.n.length;
  var COLORS = ['#7d8aa8', '#0090ff', '#fbbf24', '#f472b6', '#9b7bff', '#ffffff'];
  var ctx = canvas.getContext('2d');
  var nodes = G.n.map(function(n, i){ return { name: n[0], g: n[1], deg: 0, nb: [] }; });
  G.l.forEach(function(l){ var a = nodes[l[0]], b = nodes[l[1]]; a.deg++; b.deg++; a.nb.push(l[1]); b.nb.push(l[0]); });

  // Placement : petite simulation de forces, graine fixe pour un rendu stable
  var seed = 7; function rnd(){ seed = (seed * 16807) % 2147483647; return seed / 2147483647; }
  nodes.forEach(function(n){ var a = rnd() * 6.283, r = Math.sqrt(rnd()); n.x = Math.cos(a) * r; n.y = Math.sin(a) * r; });
  var k = 0.12;
  for (var it = 0; it < 260; it++){
    var temp = 0.06 * (1 - it / 260) + 0.002;
    nodes.forEach(function(n){ n.dx = 0; n.dy = 0; });
    for (var i = 0; i < N; i++) for (var j = i + 1; j < N; j++){
      var a = nodes[i], b = nodes[j], dx = a.x - b.x, dy = a.y - b.y, d2 = dx * dx + dy * dy + 1e-4, f = k * k / d2;
      a.dx += dx * f; a.dy += dy * f; b.dx -= dx * f; b.dy -= dy * f;
    }
    G.l.forEach(function(l){
      var a = nodes[l[0]], b = nodes[l[1]], dx = a.x - b.x, dy = a.y - b.y, d = Math.sqrt(dx * dx + dy * dy) + 1e-4, f = d / k * 0.22;
      a.dx -= dx / d * f * d; a.dy -= dy / d * f * d; b.dx += dx / d * f * d; b.dy += dy / d * f * d;
    });
    nodes.forEach(function(n){
      n.dx -= n.x * 0.35; n.dy -= n.y * 0.35;
      var m = Math.sqrt(n.dx * n.dx + n.dy * n.dy) + 1e-6, s = Math.min(m, temp) / m;
      n.x += n.dx * s; n.y += n.dy * s;
    });
  }
  var rads = nodes.map(function(n){ return Math.sqrt(n.x * n.x + n.y * n.y); }).sort(function(a, b){ return a - b; });
  var maxR = rads[Math.floor(N * 0.85)];
  nodes.forEach(function(n){ var r = Math.sqrt(n.x * n.x + n.y * n.y) / maxR; if (r > 1.25) { n.x *= 1.25 / r; n.y *= 1.25 / r; } });
  nodes.forEach(function(n){ n.x /= maxR; n.y /= maxR; n.r = 1.6 + Math.sqrt(n.deg) * 0.9; });

  var degs = nodes.map(function(n){ return n.deg; }).sort(function(a, b){ return b - a; }), LBL = degs[Math.min(16, N - 1)];
  var hub = 0; nodes.forEach(function(n, i){ if (n.g !== 5 && n.deg > nodes[hub].deg) hub = i; });
  var W, H, dpr;
  function size(){ dpr = Math.min(devicePixelRatio || 1, 2); W = canvas.clientWidth; H = canvas.clientHeight;
    canvas.width = W * dpr; canvas.height = H * dpr; }
  size(); addEventListener('resize', size);

  // view = { scale, cx, cy, focus (0..1), labels (0..1), dim (0..1), spin }
  function draw(v){
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, W, H);
    var R = Math.min(W, H) * 0.45 * v.scale, cs = Math.cos(v.spin), sn = Math.sin(v.spin);
    var ox = W / 2, oy = H * (v.cy || 0.5), f = v.focus, h = nodes[hub];
    var hx = h.x * cs - h.y * sn, hy = h.x * sn + h.y * cs;
    function px(n){ var x = n.x * cs - n.y * sn, y = n.x * sn + n.y * cs;
      return [ox + (x - hx * v.pan) * R, oy + (y - hy * v.pan) * R]; }
    var P = nodes.map(px), isNb = {};
    h.nb.forEach(function(i){ isNb[i] = 1; }); isNb[hub] = 1;
    ctx.lineWidth = 0.7;
    G.l.forEach(function(l){
      var on = (l[0] === hub || l[1] === hub);
      var a = on ? 0.14 + 0.6 * f : 0.14 * (1 - 0.75 * f);
      a *= (1 - v.dim);
      if (a < 0.01) return;
      ctx.strokeStyle = on && f > 0 ? 'rgba(160,140,255,' + a + ')' : 'rgba(255,255,255,' + a + ')';
      ctx.beginPath(); ctx.moveTo(P[l[0]][0], P[l[0]][1]); ctx.lineTo(P[l[1]][0], P[l[1]][1]); ctx.stroke();
    });
    var small = W < 700, rs = Math.max(0.6, Math.min(v.scale, small ? 1.4 : 2.6));
    nodes.forEach(function(n, i){
      var a = isNb[i] ? 1 : 1 - 0.7 * f; a *= (1 - v.dim * 0.85);
      ctx.globalAlpha = a; ctx.fillStyle = COLORS[n.g];
      ctx.beginPath(); ctx.arc(P[i][0], P[i][1], n.r * rs * (i === hub ? 1 + f * 0.6 : 1), 0, 6.283); ctx.fill();
    });
    ctx.globalAlpha = 1;
    if (v.labels > 0.01){
      ctx.font = '500 ' + (small ? 11 : Math.round(11 + v.scale)) + 'px Inter, -apple-system, BlinkMacSystemFont, sans-serif';
      ctx.textAlign = 'center';
      nodes.forEach(function(n, i){
        var show = f > 0.3 ? (isNb[i] && (i === hub || n.deg >= degs[small ? 14 : 40])) : n.deg > (small ? degs[8] : LBL);
        if (!show) return;
        var x = P[i][0], y = P[i][1];
        if (i !== hub && f > 0.3 && Math.abs(x - P[hub][0]) < 140 && Math.abs(y - P[hub][1]) < 34) return;
        if (x < -40 || x > W + 40 || y < -20 || y > H + 20) return;
        ctx.fillStyle = 'rgba(255,255,255,' + (v.labels * (1 - v.dim) * (i === hub ? 1 : 0.78)) + ')';
        ctx.fillText(n.name.length > 34 ? n.name.slice(0, 32) + '…' : n.name, x, y + n.r * rs + 14);
      });
    }
  }
  return { draw: draw, size: size, hubName: nodes[hub].name };
};
