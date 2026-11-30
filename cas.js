/* Hailp — simulation des cas d'usage (fenêtre partagée en deux) */
(function(){
  var TOOLS = window.HAILP_TOOLS;
  var data = JSON.parse(document.getElementById('cas-data').textContent);
  var byId = {}; data.forEach(function(c){ byId[c.id] = c; });
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  function ic(k){ return '<svg><use href="#t-' + k + '"/></svg>'; }
  function chip(k){ return '<span class="tool" data-k="' + k + '">' + ic(k) + TOOLS[k] + '</span>'; }
  function wave(){ var h = [6,12,18,10,20,14,8,16,22,12,6,14,18,10,8,16,12,20,10,6], s = '';
    h.forEach(function(x){ s += '<i style="height:' + x + 'px"></i>'; }); return '<span class="wave">' + s + '</span>'; }
  function esc(t){ return t.replace(/[&<>]/g, function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;'}[c]; }); }

  var ov = document.createElement('div');
  ov.className = 'sim-ov'; ov.setAttribute('role', 'dialog'); ov.setAttribute('aria-modal', 'true');
  ov.innerHTML = '<div class="sim"><button class="sim-close" aria-label="Fermer">×</button><div class="sim-side"></div><div class="sim-main"></div></div>';
  document.body.appendChild(ov);
  var side = ov.querySelector('.sim-side'), main = ov.querySelector('.sim-main'), timers = [], last;

  function clear(){ timers.forEach(clearTimeout); timers = []; }
  function at(ms, fn){ timers.push(setTimeout(fn, reduce ? 0 : ms)); }

  var BRAND = { mails: 'b-outlook', agenda: 'b-gcal', crm: 'b-hubspot', reunions: 'b-teams', fichiers: 'b-onedrive', logiciel: 'b-erp', web: 'b-chrome', memoire: 'b-memoire' };
  function logo(k){ return '<svg><use href="#' + BRAND[k] + '"/></svg>'; }
  var AV = '<span class="av"><svg><use href="#logo"/></svg></span>';

  function play(c){
    clear();
    var h = '<div class="chat-head">' + AV + '<span><b>Second</b><small>répond en quelques secondes</small></span></div><div class="chat">';
    h += '<div class="sys">' + esc(c.ctx) + '</div>';
    c.steps.forEach(function(s){
      if (s.t === 'you') h += '<div class="bub me">' + (s.voice ? '<div class="voice"><span class="pl"><svg><use href="#i-play"/></svg></span>' + wave() + '<span class="du">' + s.voice + '</span></div><div class="tr">« ' + esc(s.text) + ' »</div>' : esc(s.text)) + '</div>';
      if (s.t === 'auto') h += '<div class="sys">Tâche programmée · ' + esc(s.text) + '</div>';
      if (s.t === 'work') h += '<div class="uses">Second consulte <span class="logos">' + c.tools.map(logo).join('') + '</span></div><div class="row-sec typing">' + AV + '<div class="bub sec"><span class="dotsb"><i></i><i></i><i></i></span></div></div>';
      if (s.t === 'sec') h += '<div class="row-sec">' + AV + '<div class="bub sec">' + esc(s.text) + '</div></div>';
      if (s.t === 'res') h += '<div class="row-sec">' + AV + '<div class="bub sec done"><div class="lab">Prêt à relire</div><ul>' + s.items.map(function(i){
        return '<li><svg><use href="#i-check"/></svg>' + esc(i) + '</li>'; }).join('') + '</ul></div></div>';
    });
    h += '</div><div class="chat-foot"><small>Exemple fictif, construit à partir de cas réels.</small><button class="replay">Rejouer</button></div>';
    main.innerHTML = h;
    main.querySelector('.replay').onclick = function(){ play(c); };
    var els = main.querySelectorAll('.chat > *'), t = 250;
    Array.prototype.forEach.call(els, function(el){
      if (el.classList.contains('typing')) {
        at(t, function(){ el.classList.add('in'); });
        t += 1300; at(t, function(){ el.style.display = 'none'; });
        return;
      }
      at(t, function(){ el.classList.add('in'); });
      if (el.classList.contains('uses')) {
        var lg = el.querySelectorAll('svg');
        Array.prototype.forEach.call(lg, function(x, i){ at(t + 250 + i * 260, function(){ x.classList.add('lit'); }); });
        t += 200;
      } else t += el.classList.contains('me') ? 1200 : el.classList.contains('sys') ? 700 : 1400;
    });
  }

  function open(id){
    var c = byId[id]; if (!c) return;
    side.innerHTML = '<h3>' + esc(c.title) + '</h3>' +
      '<div><div class="lab">Le problème</div><p>' + esc(c.pb) + '</p></div>' +
      '<div><div class="lab">Ce que fait Second</div><p>' + esc(c.how) + '</p></div>' +
      '<div><div class="lab">Ce que vous validez</div><p>' + esc(c.valid) + '</p></div>' +
      '<div><div class="lab">Outils utilisés</div><div class="tools">' + c.tools.map(function(k){ return '<span class="tool">' + logo(k) + TOOLS[k] + '</span>'; }).join('') + '</div></div>';
    last = document.activeElement;
    ov.classList.add('open'); document.body.style.overflow = 'hidden';
    ov.querySelector('.sim').scrollTop = 0;
    ov.querySelector('.sim-close').focus();
    play(c);
  }
  function close(){ clear(); ov.classList.remove('open'); document.body.style.overflow = ''; if (last) last.focus(); }

  ov.addEventListener('click', function(e){ if (e.target === ov || e.target.classList.contains('sim-close')) close(); });
  addEventListener('keydown', function(e){ if (e.key === 'Escape' && ov.classList.contains('open')) close(); });
  document.addEventListener('click', function(e){
    var b = e.target.closest('[data-case]'); if (b) { e.preventDefault(); open(b.getAttribute('data-case')); }
  });

  // Filtres
  var btns = document.querySelectorAll('.filters button');
  Array.prototype.forEach.call(btns, function(b){ b.addEventListener('click', function(){
    Array.prototype.forEach.call(btns, function(x){ x.classList.toggle('on', x === b); });
    var f = b.getAttribute('data-f');
    document.querySelectorAll('[data-cat]').forEach(function(c){ c.hidden = !(f === 'tous' || c.getAttribute('data-cat') === f); });
  }); });

  if (location.hash && byId[location.hash.slice(1)]) open(location.hash.slice(1));
})();
