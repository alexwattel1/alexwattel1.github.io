/* Hailp — scènes épinglées : chaque .stack[data-scene] expose sa progression (0 à 1).
   Les enfants [data-a][data-b] reçoivent .on quand la progression est dans leur fenêtre. */
window.HailpScenes = (function(){
  var list = [], ticking = false;
  function clamp(x, a, b){ return Math.max(a, Math.min(b, x)); }
  function update(){
    ticking = false;
    list.forEach(function(s){
      var r = s.el.getBoundingClientRect(), d = r.height - innerHeight;
      var p = d > 0 ? clamp(-r.top / d, 0, 1) : (r.top < 0 ? 1 : 0);
      if (p === s.p) return; s.p = p;
      s.el.style.setProperty('--p', p.toFixed(4));
      s.items.forEach(function(it){ var on = p >= it.a && p < it.b; if (on !== it.on) { it.on = on; it.el.classList.toggle('on', on); } });
      s.cbs.forEach(function(cb){ cb(p); });
    });
  }
  function kick(){ if (!ticking) { ticking = true; requestAnimationFrame(update); } }
  addEventListener('scroll', kick, { passive: true }); addEventListener('resize', kick);
  function add(el){
    var s = { el: el, p: -1, cbs: [], items: [] };
    el.querySelectorAll('[data-a]').forEach(function(x){ s.items.push({ el: x, a: +x.getAttribute('data-a'), b: +(x.getAttribute('data-b') || 1.01), on: false }); });
    list.push(s); kick(); return s;
  }
  document.querySelectorAll('.stack[data-scene]').forEach(add);
  return { get: function(el){ for (var i = 0; i < list.length; i++) if (list[i].el === el) return list[i]; return add(el); },
           on: function(el, cb){ var s = this.get(el); s.cbs.push(cb); s.p = -1; kick(); }, kick: kick };
})();

/* Scène « graphe » : nuage de points → zoom → note reliée → fiche qui s'écrit. Options via data-* sur la section. */
window.HailpGraphScene = function(section){
  var canvas = section.querySelector('canvas'), g = HailpGraph(canvas), p = 0, on = false, spin = 0, last = 0;
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var type = section.querySelectorAll('[data-type]');
  var cfg = { zoomA: +(section.dataset.zoomA || 0.06), zoomB: +(section.dataset.zoomB || 0.45), focA: +(section.dataset.focA || 0.48), focB: +(section.dataset.focB || 0.64),
              dimA: +(section.dataset.dimA || 0.72), dimB: +(section.dataset.dimB || 0.82), typeA: +(section.dataset.typeA || 0.8), typeB: +(section.dataset.typeB || 0.96) };
  function clamp(x, a, b){ return Math.max(a, Math.min(b, x)); }
  function seg(a, b){ return clamp((p - a) / (b - a), 0, 1); }
  function ease(t){ return t < .5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2; }
  function frame(t){
    if (!on) return;
    spin += reduce ? 0 : Math.min(50, t - (last || t)) * 0.00004; last = t;
    var zoom = ease(seg(cfg.zoomA, cfg.zoomB)), foc = ease(seg(cfg.focA, cfg.focB)), dim = ease(seg(cfg.dimA, cfg.dimB));
    g.draw({ scale: 0.3 + zoom * 1.2 + foc * 0.8, cy: 0.62 - foc * 0.04, pan: foc, focus: foc, labels: seg(cfg.zoomA + 0.2, cfg.zoomA + 0.34), dim: dim * 0.8, spin: spin });
    requestAnimationFrame(frame);
  }
  HailpScenes.on(section, function(v){
    p = v;
    var w = seg(cfg.typeA, cfg.typeB), n = type.length;
    type.forEach(function(el, i){
      var t = el.getAttribute('data-type'), local = clamp(w * n - i, 0, 1);
      el.textContent = local >= 1 ? t : t.slice(0, Math.round(local * t.length));
      el.classList.toggle('typing', local > 0 && local < 1);
    });
  });
  new IntersectionObserver(function(es){ var v = es[0].isIntersecting; if (v && !on) { on = true; g.size(); last = 0; requestAnimationFrame(frame); } on = v; }).observe(section);
};
