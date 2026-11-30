# Illustrations des 6 éléments de personnalisation (SVG, esprit « objets brillants qui flottent »)
DEFS = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<linearGradient id="gP" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#c7b8ff"/><stop offset="1" stop-color="#6a4cff"/></linearGradient>
<linearGradient id="gB" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9fd0ff"/><stop offset="1" stop-color="#0a7cff"/></linearGradient>
<linearGradient id="gK" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffd0ea"/><stop offset="1" stop-color="#ec5fa8"/></linearGradient>
<linearGradient id="gY" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe8b0"/><stop offset="1" stop-color="#f6a623"/></linearGradient>
<linearGradient id="gW" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#eef0fb"/></linearGradient>
<radialGradient id="gGlow" cx=".5" cy=".55" r=".55"><stop offset="0" stop-color="#d9ceff" stop-opacity=".9"/><stop offset=".6" stop-color="#dbe9ff" stop-opacity=".45"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<filter id="fS" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="10" stdDeviation="9" flood-color="#3b2a9a" flood-opacity=".22"/></filter>
</defs></svg>'''

G = '<ellipse cx="160" cy="112" rx="150" ry="98" fill="url(#gGlow)"/>'
def gloss(x, y, w, h): return f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}" fill="#fff" opacity=".38"/>'

ILLUS = {
"p-proc": G + '''
<g class="fl f1" filter="url(#fS)"><rect x="108" y="26" width="112" height="146" rx="16" fill="url(#gW)"/><rect x="108" y="26" width="112" height="30" rx="16" fill="url(#gP)"/><rect x="108" y="44" width="112" height="12" fill="url(#gP)"/>
<g><circle cx="130" cy="80" r="9" fill="url(#gB)"/><path d="m126 80 3 3 5-6" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round"/><rect x="145" y="76" width="58" height="8" rx="4" fill="#dcdcea"/></g>
<g><circle cx="130" cy="108" r="9" fill="url(#gB)"/><path d="m126 108 3 3 5-6" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round"/><rect x="145" y="104" width="48" height="8" rx="4" fill="#dcdcea"/></g>
<g><circle cx="130" cy="136" r="9" fill="#e6e6f2"/><rect x="145" y="132" width="54" height="8" rx="4" fill="#e6e6f2"/></g></g>
<g class="fl f2" filter="url(#fS)"><circle cx="242" cy="52" r="20" fill="url(#gK)"/><path d="m233 52 6 6 11-12" stroke="#fff" stroke-width="3.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>''' + gloss(236, 44, 8, 4) + '''</g>
<g class="fl f3" filter="url(#fS)"><rect x="70" y="128" width="30" height="30" rx="9" fill="url(#gY)" transform="rotate(-12 85 143)"/>''' + gloss(80, 136, 7, 3) + '</g>',
"p-act": G + '''
<g class="fl f1" filter="url(#fS)"><path d="M92 50h136a22 22 0 0 1 22 22v40a22 22 0 0 1-22 22h-80l-24 20v-20h-32a22 22 0 0 1-22-22V72a22 22 0 0 1 22-22z" fill="url(#gB)"/>''' + gloss(112, 62, 26, 7) + '''
<text x="160" y="98" text-anchor="middle" font-family="Inter, sans-serif" font-size="13" font-weight="600" fill="#fff">« Rendez-vous terminé »</text></g>
<g class="fl f2" filter="url(#fS)"><circle cx="246" cy="44" r="19" fill="url(#gY)"/><path d="M249 31l-11 15h8l-4 12 12-16h-8z" fill="#fff"/></g>
<g class="fl f3" filter="url(#fS)"><rect x="196" y="140" width="92" height="26" rx="13" fill="#fff"/><circle cx="210" cy="153" r="7" fill="#d9f5e6"/><path d="m207 153 2 2 4-4" stroke="#1a9b55" stroke-width="2" fill="none" stroke-linecap="round"/><rect x="222" y="149" width="54" height="7" rx="3.5" fill="#dcdcea"/></g>
<g class="fl f4" filter="url(#fS)"><rect x="40" y="150" width="78" height="24" rx="12" fill="#fff"/><circle cx="53" cy="162" r="6.5" fill="#d9f5e6"/><path d="m50 162 2 2 4-4" stroke="#1a9b55" stroke-width="2" fill="none" stroke-linecap="round"/><rect x="64" y="158" width="44" height="7" rx="3.5" fill="#dcdcea"/></g>''',
"p-agent": G + '''
<g class="fl f1" filter="url(#fS)"><line x1="160" y1="44" x2="160" y2="28" stroke="#9b86ff" stroke-width="5" stroke-linecap="round"/><circle cx="160" cy="24" r="9" fill="url(#gK)"/>
<rect x="100" y="44" width="120" height="104" rx="34" fill="url(#gP)"/>''' + gloss(128, 60, 22, 7) + '''<rect x="118" y="72" width="84" height="44" rx="22" fill="#1b1640"/><circle cx="143" cy="94" r="8" fill="#8fd0ff"/><circle cx="177" cy="94" r="8" fill="#8fd0ff"/>
<rect x="142" y="126" width="36" height="7" rx="3.5" fill="#fff" opacity=".7"/></g>
<g class="fl f2" filter="url(#fS)"><circle cx="252" cy="70" r="22" fill="url(#gW)"/><circle cx="252" cy="70" r="16" fill="none" stroke="#6a4cff" stroke-width="2.4"/><path d="M252 60v10l7 5" stroke="#6a4cff" stroke-width="2.6" fill="none" stroke-linecap="round"/></g>
<g class="fl f3" filter="url(#fS)"><rect x="52" y="112" width="40" height="40" rx="10" fill="url(#gW)"/><rect x="52" y="112" width="40" height="12" rx="6" fill="url(#gB)"/><text x="72" y="145" text-anchor="middle" font-family="Inter, sans-serif" font-size="14" font-weight="700" fill="#0a7cff">7 h</text></g>''',
"p-mem": G + '''
<g class="fl f1"><path d="M108 70 160 120 222 66M160 120l-6 46M108 70l114-4" stroke="#b7a8ff" stroke-width="4" stroke-linecap="round" fill="none"/></g>
<g class="fl f1" filter="url(#fS)"><circle cx="160" cy="120" r="30" fill="url(#gP)"/>''' + gloss(150, 108, 11, 6) + '''</g>
<g class="fl f2" filter="url(#fS)"><circle cx="108" cy="70" r="20" fill="url(#gB)"/>''' + gloss(101, 62, 7, 4) + '''</g>
<g class="fl f3" filter="url(#fS)"><circle cx="222" cy="66" r="22" fill="url(#gK)"/>''' + gloss(214, 58, 8, 4) + '''</g>
<g class="fl f4" filter="url(#fS)"><circle cx="154" cy="168" r="15" fill="url(#gY)"/>''' + gloss(149, 162, 5, 3) + '</g>',
"p-ton": G + '''
<g class="fl f1" filter="url(#fS)"><rect x="92" y="38" width="120" height="136" rx="14" fill="url(#gW)" transform="rotate(-6 152 106)"/>
<g transform="rotate(-6 152 106)"><rect x="110" y="62" width="70" height="8" rx="4" fill="#dcdcea"/><rect x="110" y="82" width="84" height="8" rx="4" fill="#dcdcea"/><rect x="110" y="102" width="60" height="8" rx="4" fill="#dcdcea"/>
<path d="M112 136c10-10 18 8 28-2s16 6 26-4" stroke="#6a4cff" stroke-width="3" fill="none" stroke-linecap="round"/></g></g>
<g class="fl f2" filter="url(#fS)"><g transform="rotate(38 220 100)"><rect x="210" y="40" width="22" height="104" rx="11" fill="url(#gP)"/><path d="M210 140h22l-11 24z" fill="#ffd7a8"/><path d="M217 154h8l-4 10z" fill="#3b2a9a"/>''' + gloss(216, 60, 4, 14) + '''</g></g>
<g class="fl f3" filter="url(#fS)"><path d="M48 52h46a12 12 0 0 1 12 12v16a12 12 0 0 1-12 12H70l-12 10V92H48a12 12 0 0 1-12-12V64a12 12 0 0 1 12-12z" fill="url(#gK)"/><circle cx="58" cy="72" r="3.5" fill="#fff"/><circle cx="71" cy="72" r="3.5" fill="#fff"/><circle cx="84" cy="72" r="3.5" fill="#fff"/></g>''',
"p-plug": G + '''
<g class="fl f1"><path d="M160 104 84 58M160 104 248 56M160 104 70 152M160 104 252 150" stroke="#b7a8ff" stroke-width="3" stroke-dasharray="2 7" stroke-linecap="round"/></g>
<g class="fl f1" filter="url(#fS)"><circle cx="160" cy="104" r="36" fill="#fff"/><use href="#logo" x="136" y="80" width="48" height="48"/></g>
<g class="fl f2" filter="url(#fS)"><rect x="62" y="36" width="44" height="44" rx="13" fill="#fff"/><use href="#b-outlook" x="70" y="44" width="28" height="28"/></g>
<g class="fl f3" filter="url(#fS)"><rect x="226" y="34" width="44" height="44" rx="13" fill="#fff"/><use href="#b-gmail" x="234" y="42" width="28" height="28"/></g>
<g class="fl f4" filter="url(#fS)"><rect x="48" y="130" width="44" height="44" rx="13" fill="#fff"/><use href="#b-hubspot" x="56" y="138" width="28" height="28"/></g>
<g class="fl f2" filter="url(#fS)"><rect x="230" y="128" width="44" height="44" rx="13" fill="#fff"/><use href="#b-excel" x="238" y="136" width="28" height="28"/></g>''',
}

def svg(k):
    return f'<svg class="illus" viewBox="0 0 320 200" aria-hidden="true">{ILLUS[k]}</svg>'

ILLUS.update({
"m-clients": G + '''
<g class="fl f2" filter="url(#fS)"><path d="M70 66h52l12 12h96a12 12 0 0 1 12 12v66a12 12 0 0 1-12 12H70a12 12 0 0 1-12-12V78a12 12 0 0 1 12-12z" fill="url(#gB)"/>''' + gloss(100, 80, 24, 6) + '''</g>
<g class="fl f1" filter="url(#fS)"><rect x="104" y="40" width="150" height="96" rx="16" fill="url(#gW)"/><circle cx="134" cy="76" r="18" fill="url(#gP)"/><circle cx="134" cy="70" r="6.5" fill="#fff"/><path d="M122 86a12 12 0 0 1 24 0" fill="#fff"/>
<rect x="162" y="64" width="72" height="9" rx="4.5" fill="#1d1d1f" opacity=".75"/><rect x="162" y="81" width="54" height="7" rx="3.5" fill="#dcdcea"/><rect x="122" y="108" width="112" height="7" rx="3.5" fill="#e6e6f2"/></g>
<g class="fl f3" filter="url(#fS)"><rect x="214" y="146" width="86" height="28" rx="14" fill="#fff"/><text x="257" y="165" text-anchor="middle" font-family="Inter, sans-serif" font-size="12" font-weight="600" fill="#6a4cff">3 dossiers</text></g>''',
"m-dec": G + '''
<g class="fl f1" filter="url(#fS)"><rect x="96" y="30" width="128" height="150" rx="16" fill="url(#gW)"/><rect x="114" y="54" width="80" height="8" rx="4" fill="#1d1d1f" opacity=".7"/><rect x="114" y="74" width="92" height="7" rx="3.5" fill="#dcdcea"/><rect x="114" y="90" width="70" height="7" rx="3.5" fill="#dcdcea"/><rect x="114" y="106" width="84" height="7" rx="3.5" fill="#dcdcea"/></g>
<g class="fl f2" filter="url(#fS)"><circle cx="214" cy="140" r="28" fill="url(#gK)"/>''' + gloss(204, 128, 10, 5) + '''<path d="m200 140 10 10 18-20" stroke="#fff" stroke-width="4.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>
<g class="fl f3" filter="url(#fS)"><rect x="30" y="56" width="92" height="28" rx="14" fill="#fff"/><text x="76" y="75" text-anchor="middle" font-family="Inter, sans-serif" font-size="12" font-weight="600" fill="#0a7cff">Décidé le 12/10</text></g>
<g class="fl f4" filter="url(#fS)"><rect x="40" y="132" width="40" height="40" rx="12" fill="#fff"/><use href="#b-teams" x="48" y="140" width="24" height="24"/></g>''',
"m-fonct": G + '''
<g class="fl f1"><path d="M160 74v26M160 100H96v22M160 100h64v22" stroke="#b7a8ff" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>
<g class="fl f1" filter="url(#fS)"><circle cx="160" cy="50" r="26" fill="url(#gP)"/>''' + gloss(151, 39, 9, 5) + '''<circle cx="160" cy="44" r="8" fill="#fff"/><path d="M146 64a14 14 0 0 1 28 0" fill="#fff"/></g>
<g class="fl f2" filter="url(#fS)"><circle cx="96" cy="146" r="24" fill="url(#gB)"/>''' + gloss(88, 136, 8, 4) + '''<circle cx="96" cy="140" r="7.5" fill="#fff"/><path d="M83 159a13 13 0 0 1 26 0" fill="#fff"/></g>
<g class="fl f3" filter="url(#fS)"><circle cx="224" cy="146" r="24" fill="url(#gK)"/>''' + gloss(216, 136, 8, 4) + '''<circle cx="224" cy="140" r="7.5" fill="#fff"/><path d="M211 159a13 13 0 0 1 26 0" fill="#fff"/></g>
<g class="fl f4" filter="url(#fS)"><rect x="236" y="54" width="70" height="26" rx="13" fill="#fff"/><text x="271" y="72" text-anchor="middle" font-family="Inter, sans-serif" font-size="12" font-weight="600" fill="#1a9b55">Valide</text></g>''',
"m-actu": G + '''
<g class="fl f1" filter="url(#fS)"><rect x="92" y="34" width="136" height="140" rx="18" fill="url(#gW)"/><rect x="92" y="34" width="136" height="34" rx="18" fill="url(#gB)"/><rect x="92" y="52" width="136" height="16" fill="url(#gB)"/>
<rect x="110" y="84" width="100" height="18" rx="6" fill="#eaf3fe"/><rect x="110" y="110" width="76" height="18" rx="6" fill="#f1ecff"/><rect x="110" y="136" width="90" height="18" rx="6" fill="#ffe8f3"/></g>
<g class="fl f2" filter="url(#fS)"><rect x="232" y="70" width="44" height="44" rx="13" fill="#fff"/><use href="#b-outlook" x="240" y="78" width="28" height="28"/></g>
<g class="fl f3" filter="url(#fS)"><circle cx="70" cy="132" r="20" fill="url(#gY)"/><path d="M62 136h16l-2-3v-6a6 6 0 0 0-12 0v6z" fill="#fff"/><circle cx="70" cy="140" r="2.5" fill="#fff"/></g>''',
})
