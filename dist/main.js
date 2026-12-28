'use strict';
const $ = id => document.getElementById(id);
const NS = 'http://www.w3.org/2000/svg';
const el = (parent, tag, attrs = {}, text) => {
  const node = document.createElementNS(NS, tag);
  for (const k in attrs) node.setAttribute(k, attrs[k]);
  if (text !== undefined) node.textContent = text;
  parent.append(node);
  return node;
};
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const lerp = (a, b, t) => a + (b - a) * t;
const seg = (t, a, b) => { const x = clamp((t - a) / (b - a)); return x * x * (3 - 2 * x); };
const nb = s => s.replace(/(^|[\s„(])([aiouwz]) /gi, '$1$2\u00a0').replace(/(\d) (×|m\b|min|na|sekund)/g, '$1\u00a0$2').replace(/× /g, '×\u00a0');
const reduce = matchMedia('(prefers-reduced-motion: reduce)');
const narrow = matchMedia('(max-width:1000px)');

/* Punkt na łamanej podań; k = 0..liczba odcinków */
function along(points, k) {
  const i = Math.min(points.length - 2, Math.floor(k));
  const f = k - i;
  return [lerp(points[i][0], points[i + 1][0], f), lerp(points[i][1], points[i + 1][1], f)];
}
function trace(points, k) {
  if (k <= 0) return '';
  const whole = Math.min(points.length - 1, Math.floor(k));
  const list = points.slice(0, whole + 1);
  if (k > whole && whole < points.length - 1) list.push(along(points, k));
  return 'M' + list.map(p => p[0].toFixed(1) + ' ' + p[1].toFixed(1)).join('L');
}
function player(parent, kind, num, r = 13) {
  const g = el(parent, 'g', { class: 'pl ' + kind });
  el(g, 'circle', { r: kind === 'us' ? r : r * .78 });
  if (num) el(g, 'text', {}, num);
  return g;
}

/* ---------- Tablica w otwarciu ---------- */
const hero = (() => {
  const svg = $('hero-board');
  const lines = el(svg, 'g', { fill: 'none', stroke: '#cfe6d3', 'stroke-opacity': .45, 'stroke-width': 1.3 });
  el(lines, 'path', { d: 'M4 4h292v202H4zM150 4v202M4 55h42v100H4M296 55h-42v100h42' });
  el(lines, 'circle', { cx: 150, cy: 105, r: 28 });
  const route = [[48, 150], [104, 168], [138, 92], [210, 62], [252, 112]];
  const path = el(svg, 'path', { fill: 'none', stroke: '#c0f68b', 'stroke-width': 2.4, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' });
  [[82, 118], [128, 140], [172, 104], [186, 40], [226, 150]].forEach(([x, y]) => player(svg, 'op', '', 9).setAttribute('transform', `translate(${x} ${y})`));
  const us = route.map(([x, y], i) => { const g = player(svg, 'us', '', 9); g.setAttribute('transform', `translate(${x} ${y})`); return g; });
  const ball = el(svg, 'circle', { r: 4, fill: '#fff', stroke: '#11271e', 'stroke-width': 1.2 });
  const draw = ms => {
    // cztery podania, chwila oddechu, powtórka
    const t = (ms % 6400) / 6400;
    let k = 0;
    for (let i = 0; i < 4; i++) k += seg(t, .06 + i * .17, .17 + i * .17);
    path.setAttribute('d', trace(route, k));
    path.style.opacity = 1 - seg(t, .9, .99);
    const [x, y] = along(route, k);
    ball.setAttribute('transform', `translate(${x} ${y})`);
    us.forEach((g, i) => {
      const near = clamp(1 - Math.abs(k - i) * 3.2);
      g.setAttribute('transform', `translate(${route[i][0]} ${route[i][1]}) scale(${1 + near * .28})`);
    });
  };
  draw(4700);
  return draw;
})();

/* ---------- Boisko: od meczu do treningu (1 m = 10 jednostek) ---------- */
const story = (() => {
  const section = $('akcja'), stage = $('stage'), svg = $('story-svg');
  const items = [...section.querySelectorAll('.story-steps li')];
  const buttons = [...section.querySelectorAll('.story-nav button')];
  const bounds = [0, .25, .5, .79, 1];
  const rest = [.2, .46, .76, .95];

  for (let i = -8; i < 20; i++) if (i % 2) el(svg, 'rect', { x: i * 87.5, y: -900, width: 87.5, height: 2500, fill: '#fff', opacity: .028 });
  const pitch = el(svg, 'g', { fill: 'none', stroke: '#a9cbb2', 'stroke-width': 2.2 });
  el(pitch, 'path', { d: 'M0 0h1050v680H0zM525 0v680M0 138h165v404H0M0 248h55v184H0M1050 138H885v404h165M1050 248h-55v184h55M165 267a91 91 0 0 1 0 146M885 267a91 91 0 0 0 0 146' });
  el(pitch, 'circle', { cx: 525, cy: 340, r: 91 });

  const zone = el(svg, 'g');
  const field = el(zone, 'rect', { fill: '#c0f68b', 'fill-opacity': .1, stroke: '#c0f68b', 'stroke-width': 1.4 });
  const half = el(zone, 'path', { stroke: '#c0f68b', 'stroke-width': 1.2, 'stroke-dasharray': '5 5' });
  const cones = [0, 1, 2, 3].map(() => el(zone, 'path', { d: 'M-3.6 3 0-4.5 3.6 3z', fill: '#fff' }));
  const wide = el(zone, 'text', { fill: '#fff', 'text-anchor': 'middle', style: 'font:700 11px var(--type)' });
  const tall = el(zone, 'text', { fill: '#fff', 'text-anchor': 'start', style: 'font:700 11px var(--type)' });

  const lost = el(svg, 'path', { fill: 'none', stroke: '#fff', 'stroke-width': 3, 'stroke-dasharray': '3 10', 'stroke-linecap': 'round' });
  const good = el(svg, 'path', { fill: 'none', stroke: '#c0f68b', 'stroke-width': 3, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' });
  const cross = el(svg, 'path', { d: 'M-15-15 15 15M15-15-15 15', stroke: '#fff', 'stroke-width': 5, 'stroke-linecap': 'round' });
  const ring = el(svg, 'circle', { fill: 'none', stroke: '#c0f68b', 'stroke-width': 2.5 });

  // [rodzaj, numer, pozycja w meczu, pozycja w ćwiczeniu lub brak]
  const squad = [
    ['us', 1, [60, 340]], ['us', 3, [290, 90]], ['us', 5, [195, 235]], ['us', 10, [520, 235]], ['us', 7, [660, 590]], ['us', 11, [660, 95]], ['us', 9, [715, 345]],
    ['us', 4, [200, 430], [235, 400]], ['us', 2, [285, 590], [285, 468]], ['us', 6, [340, 350], [325, 335]], ['us', 8, [455, 465], [425, 420]],
    ['op', '', [300, 200]], ['op', '', [560, 265]], ['op', '', [600, 420]], ['op', '', [740, 130]], ['op', '', [770, 270]], ['op', '', [775, 410]], ['op', '', [735, 555]], ['op', '', [990, 340]],
    ['op', '', [252, 462], [275, 405], [360, 420]], ['op', '', [388, 318], [352, 388], [420, 330]], ['op', '', [345, 575], [370, 455], [420, 540]]
  ].map(([kind, num, match, drill, from]) => ({ g: player(svg, kind, num), match, drill, from: from || match }));
  const ball = el(svg, 'circle', { r: 7, fill: '#fff', stroke: '#0f3426', 'stroke-width': 2 });

  let box = { w: 1, h: 1 }, now = -1, active = 0;
  const put = (node, x, y, s = 1) => node.setAttribute('transform', `translate(${x.toFixed(2)} ${y.toFixed(2)}) scale(${s.toFixed(3)})`);

  function draw(t) {
    const small = narrow.matches;
    const zoomIn = seg(t, .27, .42), drill = seg(t, .5, .64), grow = seg(t, .8, .89);

    // kamera: całe boisko, miejsce straty, pole ćwiczenia
    const cams = small ? [[110, 40, 700, 600], [140, 260, 370, 340], [175, 275, 330, 250]] : [[-10, -10, 1070, 700], [90, 180, 480, 440], [165, 270, 330, 260]];
    const cam = cams[0].map((v, i) => lerp(lerp(v, cams[1][i], zoomIn), cams[2][i], drill));
    const area = small ? (box.h < 640 ? [.04, .05, .92, .38] : [.04, .17, .92, .33]) : [.45, .07, .52, .8];
    const k = Math.min(area[2] * box.w / cam[2], area[3] * box.h / cam[3]);
    const vx = cam[0] + cam[2] / 2 - (area[0] + area[2] / 2) * box.w / k;
    const vy = cam[1] + cam[3] / 2 - (area[1] + area[3] / 2) * box.h / k;
    svg.setAttribute('viewBox', `${vx} ${vy} ${box.w / k} ${box.h / k}`);
    const size = (small ? 1.5 : 1.45) * lerp(1, small ? .52 : .46, Math.max(zoomIn * .5, drill));

    const press = seg(t, 0, .09);
    const spread = p => [330 + (p[0] - 330) * lerp(1, 1.15, grow), 400 + (p[1] - 400) * lerp(1, 1.1, grow)];
    for (const p of squad) {
      let [x, y] = [lerp(p.from[0], p.match[0], press), lerp(p.from[1], p.match[1], press)];
      if (p.drill) {
        const d = spread(p.drill);
        x = lerp(x, d[0], drill); y = lerp(y, d[1], drill);
        p.g.style.opacity = 1;
      } else p.g.style.opacity = lerp(1, .22, zoomIn) * (1 - drill);
      p.x = x; p.y = y;
      put(p.g, x, y, size);
    }
    const [four, two, six, eight] = [squad[7], squad[8], squad[9], squad[10]].map(p => [p.x, p.y]);
    pitch.style.opacity = lerp(1, .13, drill);

    // strata i cofnięcie akcji
    const kick = seg(t, .09, .18), rewind = seg(t, .24, .32), away = kick * (1 - rewind);
    lost.setAttribute('d', trace([[200, 430], [770, 270]], away));
    put(cross, 770, 270, seg(t, .175, .195) * (1 - seg(t, .235, .25)) * (small ? 2 : 2.3));

    // właściwe rozwiązanie
    const plan = seg(t, .34, .4) + seg(t, .4, .46);
    const fade = 1 - seg(t, .5, .54);
    const play = seg(t, .65, .695) + seg(t, .7, .75);
    const drillRoute = drill > .5;
    good.setAttribute('d', trace([four, six, eight], drillRoute ? play : plan));
    good.style.opacity = drillRoute ? 1 : fade;
    good.setAttribute('stroke-width', lerp(4, 2, drill));
    const pulse = drillRoute ? seg(t, .74, .77) : seg(t, .33, .36) * fade;
    ring.setAttribute('cx', eight[0]); ring.setAttribute('cy', eight[1]);
    ring.setAttribute('r', (18 + pulse * 8) * size); ring.style.opacity = pulse;
    const at = away > 0 ? along([[200, 430], [770, 270]], away) : along([four, six, eight], drillRoute ? play : plan * fade);
    put(ball, at[0] + (away || plan || play ? 0 : 12 * size), at[1] + (away || plan || play ? 0 : -12 * size), size);

    // pole ćwiczenia i korekta trenera
    const w = lerp(240, 280, grow), h = lerp(180, 200, grow), x0 = 330 - w / 2, y0 = 400 - h / 2;
    zone.style.opacity = seg(t, .55, .64);
    for (const [name, v] of [['x', x0], ['y', y0], ['width', w], ['height', h]]) field.setAttribute(name, v);
    half.setAttribute('d', `M330 ${y0}v${h}`);
    [[x0, y0], [x0 + w, y0], [x0, y0 + h], [x0 + w, y0 + h]].forEach((p, i) => put(cones[i], p[0], p[1]));
    wide.setAttribute('x', 330); wide.setAttribute('y', y0 - 9); wide.textContent = Math.round(w / 10) + ' m';
    tall.setAttribute('x', x0 + w + 8); tall.setAttribute('y', 404); tall.textContent = Math.round(h / 10) + ' m';
    const tint = grow > .5 ? '#c0f68b' : '#fff';
    wide.setAttribute('fill', tint); tall.setAttribute('fill', tint);

    const step = bounds.findIndex((b, i) => t < bounds[i + 1] || i === 3);
    if (step !== active) {
      section.style.setProperty('--dir', step > active ? 1 : -1);
      items.forEach((li, i) => li.classList.toggle('on', i === step));
      buttons.forEach((b, i) => i === step ? b.setAttribute('aria-current', 'step') : b.removeAttribute('aria-current'));
      active = step;
    }
    buttons.forEach((b, i) => b.style.setProperty('--f', clamp((t - bounds[i]) / (bounds[i + 1] - bounds[i])).toFixed(3)));
  }
  const top = () => section.getBoundingClientRect().top;
  const barH = () => parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--bar'));
  let bar = barH();
  function update() {
    const y = top();
    if (y > innerHeight || y < -section.offsetHeight) return;
    stage.style.setProperty('--in', clamp(1 - (y - bar) / (innerHeight * .7)).toFixed(3));
    let t = clamp((bar - y) / (section.offsetHeight - stage.offsetHeight));
    if (reduce.matches) t = rest[Math.max(0, bounds.findLastIndex((b, i) => i < 4 && t >= b))];
    if (t !== now) draw(now = t);
  }
  function resize() { bar = barH(); box = { w: stage.clientWidth, h: stage.clientHeight }; now = -1; draw(0); update(); }
  buttons.forEach((b, i) => b.addEventListener('click', () => {
    scrollTo({ top: scrollY + top() - bar + rest[i] * (section.offsetHeight - stage.offsetHeight), behavior: reduce.matches ? 'auto' : 'smooth' });
  }));
  return { update, resize };
})();

/* ---------- Tematy tygodnia ----------
   Tor zawodnika: lista [czas, x, y]. Podanie: [start, koniec, x1, y1, x2, y2]. */
const cases = [
  {
    title: 'Reakcja po stracie', card: 'reakcja-po-stracie',
    observe: 'Po stracie najbliżsi zawodnicy zatrzymują się, a rywal od razu podaje do przodu.',
    ask: '„Przygotuj ćwiczenie, które nauczy zespół reagować od razu po stracie piłki”.',
    practice: 'Gra 4 na 4 z dwoma neutralnymi na polu 25 × 20 m. Po stracie zespół ma 5 sekund na odbiór. Udany odbiór to punkt.',
    match: {
      result: 'Trzech najbliższych zawodników stoi. Rywal podaje za ich plecy.',
      us: { 4: [[0, 90, 250]], 6: [[0, 250, 205]], 8: [[0, 330, 110]], 10: [[0, 340, 300]] },
      op: [[[0, 340, 190], [.6, 290, 198]], [[0, 190, 95], [1.9, 180, 100], [3.1, 70, 175]], [[0, 440, 120]], [[0, 450, 290]]],
      ball: [[0, 262, 196], [.6, 278, 192], [1.1, 278, 192], [1.9, 180, 112], [3.1, 72, 188]],
      passes: [[1.1, 1.9, 278, 192, 180, 112]], end: 3.3
    },
    after: {
      result: 'Najbliższy naciska, dwóch zamyka podania. Piłka wraca do nas.',
      us: { 4: [[0, 90, 250], [1.2, 150, 170]], 6: [[0, 250, 205], [.6, 250, 205], [1.3, 270, 206]], 8: [[0, 330, 110], [.5, 330, 110], [1.3, 245, 142]], 10: [[0, 340, 300], [.5, 340, 300], [1.3, 300, 252], [2.6, 420, 215]] },
      op: [[[0, 340, 190], [.6, 290, 198], [1.6, 306, 182]], [[0, 190, 95], [1.9, 180, 100]], [[0, 440, 120], [2, 410, 130]], [[0, 450, 290], [2, 420, 285]]],
      ball: [[0, 262, 196], [.6, 278, 192], [1.4, 286, 200], [1.8, 278, 218], [2.6, 408, 215]],
      passes: [[1.8, 2.6, 278, 218, 408, 215]], end: 2.9
    }
  },
  {
    title: 'Zmiana strony gry', card: 'zmiana-strony-gry',
    observe: 'Rywal przesuwa cały blok w stronę piłki. Skrzydłowy po drugiej stronie jest wolny, ale piłka dociera do niego zbyt późno.',
    ask: '„Rywal broni całym blokiem po stronie piłki. Jak go rozciągnąć i co przećwiczyć przed meczem?”',
    practice: 'Gra 5 na 5 na polu 32 × 24 m z dwoma bocznymi korytarzami. Punkt za przeniesienie piłki przez środek i przyjęcie w przeciwległym korytarzu.',
    match: {
      result: 'Cztery powolne podania przez obrońców. Rywal zdąży się przesunąć.',
      us: { 3: [[0, 170, 70]], 5: [[0, 100, 150]], 4: [[0, 100, 260]], 2: [[0, 180, 340]], 6: [[0, 240, 200]], 11: [[0, 480, 340]] },
      op: [[[0, 250, 85], [3.2, 260, 290]], [[0, 320, 60], [3.2, 340, 220]], [[0, 330, 150], [3.2, 370, 300]], [[0, 410, 95], [3.2, 440, 250]], [[0, 420, 190], [3.2, 452, 322]]],
      ball: [[0, 170, 70], [.7, 100, 150], [1, 100, 150], [1.6, 100, 260], [1.9, 100, 260], [2.5, 180, 340], [2.8, 180, 340], [3.7, 462, 340]],
      passes: [[0, .7, 170, 70, 100, 150], [1, 1.6, 100, 150, 100, 260], [1.9, 2.5, 100, 260, 180, 340], [2.8, 3.7, 180, 340, 462, 340]], end: 3.9
    },
    after: {
      result: 'Dwa szybkie podania przez środek. Skrzydłowy ma miejsce i czas.',
      us: { 3: [[0, 170, 70]], 5: [[0, 100, 150]], 4: [[0, 100, 260]], 2: [[0, 180, 340]], 6: [[0, 240, 200]], 11: [[0, 480, 340], [1.6, 480, 340], [2.6, 560, 300]] },
      op: [[[0, 250, 85], [1.6, 262, 130]], [[0, 320, 60], [1.6, 325, 95]], [[0, 330, 150], [1.6, 340, 190]], [[0, 410, 95], [1.6, 420, 140]], [[0, 420, 190], [1.6, 432, 230], [2.6, 480, 260]]],
      ball: [[0, 170, 70], [.6, 240, 200], [.75, 240, 200], [1.6, 470, 330], [2.6, 548, 292]],
      passes: [[0, .6, 170, 70, 240, 200], [.75, 1.6, 240, 200, 470, 330]], end: 2.8
    }
  },
  {
    title: 'Przyjęcie kierunkowe', card: 'przyjecie-kierunkowe',
    observe: 'Pomocnik przyjmuje piłkę tyłem do bramki rywala, a pierwszy kontakt kieruje prosto pod nogi przeciwnika.',
    ask: '„Nad czym popracować z pomocnikiem, który przyjmuje piłkę pod rywala?”',
    practice: 'Gra 2 na 1 na polu 12 × 10 m z dwiema bramkami z pachołków. Przed przyjęciem zawodnik sprawdza, gdzie jest obrońca, i pierwszym kontaktem wychodzi w wolną stronę.',
    match: {
      result: 'Pierwszy kontakt prowadzi pod rywala. Strata w środku boiska.',
      us: { 4: [[0, 100, 230]], 8: [[0, 290, 215], [.9, 290, 215], [1.4, 322, 218]], 9: [[0, 490, 110]] },
      op: [[[0, 440, 235], [1.4, 362, 224], [1.8, 352, 224], [3, 190, 150]], [[0, 520, 160]]],
      ball: [[0, 114, 228], [.9, 278, 215], [1.4, 344, 219], [1.8, 338, 220], [3, 176, 144]],
      passes: [[0, .9, 114, 228, 278, 215]], end: 3.2
    },
    after: {
      result: 'Spojrzenie przez ramię, kontakt w wolną stronę i podanie do przodu.',
      us: { 4: [[0, 100, 230]], 8: [[0, 290, 215], [.8, 290, 215], [1.6, 340, 120]], 9: [[0, 490, 110], [1.7, 490, 110], [2.5, 520, 75]] },
      op: [[[0, 440, 235], [1.1, 352, 220], [1.8, 345, 190]], [[0, 520, 160], [2.5, 535, 130]]],
      ball: [[0, 114, 228], [.8, 282, 204], [1.6, 354, 114], [1.8, 354, 114], [2.5, 508, 76]],
      passes: [[0, .8, 114, 228, 282, 204], [1.8, 2.5, 354, 114, 508, 76]], end: 2.8
    }
  }
];
const board = (() => {
  const svg = $('board-svg');
  const base = el(svg, 'g', { fill: 'none', stroke: '#a3b9a5', 'stroke-width': 2 });
  el(base, 'path', { d: 'M20 20h580M20 380h580M20 20v360M20 105h110v190H20M20 155h42v90H20M130 160a48 48 0 0 1 0 80M420 20v360' });
  el(base, 'circle', { cx: 420, cy: 200, r: 60 });
  const layer = el(svg, 'g');
  const tabs = [...document.querySelectorAll('.topics button')];
  let index = 0, version = 'match', raf = 0, timer = 0, auto = true, nodes = null;
  const at = (track, t) => {
    let i = 0;
    while (i < track.length - 1 && t >= track[i + 1][0]) i++;
    const a = track[i], b = track[i + 1];
    if (!b) return [a[1], a[2]];
    const f = seg(t, a[0], b[0]);
    return [lerp(a[1], b[1], f), lerp(a[2], b[2], f)];
  };
  function build() {
    const s = cases[index][version];
    layer.replaceChildren();
    const color = version === 'after' ? '#167547' : '#11271e';
    const lines = s.passes.map(() => el(layer, 'path', { fill: 'none', stroke: color, 'stroke-width': 3, 'stroke-linecap': 'round', 'stroke-dasharray': version === 'after' ? 'none' : '2 9' }));
    const op = s.op.map(track => [player(layer, 'op', '', 17), track]);
    const us = Object.entries(s.us).map(([n, track]) => [player(layer, 'us', n, 17), track]);
    const ball = el(layer, 'circle', { r: 7, fill: '#fff', stroke: '#11271e', 'stroke-width': 2.5 });
    nodes = { s, lines, move: [...op, ...us, [ball, s.ball]] };
  }
  function frame(t) {
    nodes.move.forEach(([g, track]) => { const [x, y] = at(track, t); g.setAttribute('transform', `translate(${x.toFixed(1)} ${y.toFixed(1)})`); });
    nodes.s.passes.forEach((p, i) => nodes.lines[i].setAttribute('d', trace([[p[2], p[3]], [p[4], p[5]]], seg(t, p[0], p[1]))));
  }
  function play() {
    cancelAnimationFrame(raf); clearTimeout(timer);
    build();
    $('v-match').setAttribute('aria-pressed', version === 'match');
    $('v-after').setAttribute('aria-pressed', version === 'after');
    $('result-line').textContent = nb(nodes.s.result);
    $('board-title').textContent = cases[index].title + ', ' + (version === 'match' ? 'w meczu: ' : 'po treningu: ') + nodes.s.result;
    if (reduce.matches) return frame(nodes.s.end);
    const start = performance.now() + 350;
    const tick = time => {
      const t = Math.max(0, (time - start) / 1000);
      frame(t);
      if (t < nodes.s.end) raf = requestAnimationFrame(tick);
      else if (auto && version === 'match') timer = setTimeout(() => { version = 'after'; play(); }, 1100);
    };
    frame(0);
    raf = requestAnimationFrame(tick);
  }
  function select(i, focus) {
    index = i; version = 'match'; auto = true;
    tabs.forEach((tab, n) => { tab.setAttribute('aria-selected', n === i); tab.tabIndex = n === i ? 0 : -1; });
    if (focus) tabs[i].focus();
    $('case').setAttribute('aria-labelledby', 'tab-' + i);
    $('case-title').textContent = cases[i].title;
    $('case-observe').textContent = nb(cases[i].observe);
    $('case-ask').textContent = nb(cases[i].ask);
    $('case-practice').textContent = nb(cases[i].practice);
    $('case-card').href = 'karty/' + cases[i].card + '.pdf';
    play();
  }
  tabs.forEach((tab, i) => {
    tab.addEventListener('click', () => select(i));
    tab.addEventListener('keydown', e => {
      const to = { ArrowDown: i + 1, ArrowRight: i + 1, ArrowUp: i - 1, ArrowLeft: i - 1, Home: 0, End: 2 }[e.key];
      if (to === undefined) return;
      e.preventDefault();
      select((to + 3) % 3, true);
    });
  });
  const show = v => { version = v; auto = false; play(); };
  $('v-match').addEventListener('click', () => show('match'));
  $('v-after').addEventListener('click', () => show('after'));
  $('replay').addEventListener('click', () => show(version));
  build(); frame(0);
  if (reduce.matches) play();
  new IntersectionObserver((entries, io) => {
    if (entries[0].isIntersecting) { io.disconnect(); if (!reduce.matches) play(); }
  }, { threshold: .55 }).observe(svg);
  return { play };
})();

/* ---------- Kalkulator ---------- */
(() => {
  const s = $('sessions'), m = $('mins'), minis = $('minis');
  for (let i = 0; i < 20; i++) { const cell = document.createElement('i'); cell.style.setProperty('--n', i % 10); minis.append(cell); }
  const word = n => n === 1 ? 'trening' : n < 5 ? 'treningi' : 'treningów';
  let seen = false;
  function update() {
    const a = Number(s.value), b = Number(m.value), total = a * b * 4, matches = total / 90;
    const h = Math.floor(total / 60), rest = total % 60;
    $('sessions-output').textContent = a;
    $('mins-output').textContent = b + ' min';
    $('result').textContent = [h ? h + '\u00a0godz.' : '', rest ? rest + '\u00a0min' : ''].filter(Boolean).join(' ');
    const rounded = Math.round(matches * 10) / 10;
    const noun = Number.isInteger(rounded) ? (rounded === 1 ? 'mecz' : rounded < 5 ? 'mecze' : 'meczów') : 'meczu';
    $('matches').textContent = 'To tyle, co ' + rounded.toLocaleString('pl') + ' ' + noun + ' po 90 minut.';
    $('formula').textContent = `${a} ${word(a)} × ${b} min × 4 tygodnie = ${total} min`;
    [s, m].forEach(i => i.style.setProperty('--v', (i.value - i.min) / (i.max - i.min) * 100 + '%'));
    if (seen) [...minis.children].forEach((c, i) => c.style.setProperty('--f', clamp(matches - i)));
  }
  s.addEventListener('input', update); m.addEventListener('input', update);
  update();
  new IntersectionObserver((e, io) => { if (e[0].isIntersecting) { io.disconnect(); seen = true; update(); } }, { threshold: .4 }).observe(minis);
})();

/* ---------- Bramka ---------- */
const goal = (() => {
  const box = $('goal'), canvas = $('net'), ctx = canvas.getContext('2d');
  let w = 0, h = 0, raf = 0, shot = null;
  function paint(hx = 0, hy = 0, push = 0, ball = null) {
    ctx.clearRect(0, 0, w, h);
    ctx.strokeStyle = 'rgba(214,234,218,.2)';
    ctx.lineWidth = 1.4;
    const gap = w < 600 ? 30 : 40, reach = Math.min(w, 900) * .2;
    const bend = (x, y) => {
      const dx = x - hx, dy = y - hy, f = push * Math.exp(-(dx * dx + dy * dy) / (2 * reach * reach));
      return [x - dx * f * .42, y - dy * f * .42 + f * 16];
    };
    ctx.beginPath();
    const run = (n, len, point) => {
      for (let i = 1; i * gap < n; i++) for (let j = 0; j <= len; j += gap / 2) {
        const [x, y] = push ? bend(...point(i * gap, j)) : point(i * gap, j);
        j ? ctx.lineTo(x, y) : ctx.moveTo(x, y);
      }
    };
    run(w, h + gap, (a, b) => [a, b]);
    run(h, w + gap, (a, b) => [b, a]);
    ctx.stroke();
    if (ball) {
      ctx.save(); ctx.translate(ball.x, ball.y); ctx.rotate(ball.spin); ctx.scale(ball.r, ball.r);
      ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(0, 0, 1, 0, 7); ctx.fill();
      ctx.save(); ctx.clip(); ctx.fillStyle = '#11271e';
      const spot = (cx, cy, r, turn) => { ctx.beginPath(); for (let i = 0; i < 5; i++) ctx.lineTo(cx + r * Math.sin(turn + i * 1.2566), cy - r * Math.cos(turn + i * 1.2566)); ctx.fill(); };
      spot(0, 0, .32, 0);
      for (let i = 0; i < 5; i++) spot(.98 * Math.sin(i * 1.2566), -.98 * Math.cos(i * 1.2566), .3, i * 1.2566 + Math.PI);
      ctx.restore(); ctx.restore();
    }
  }
  function tick(time) {
    const t = (time - shot.start) / 1000, fly = clamp(t / .62), after = Math.max(0, t - .62);
    const hx = w * shot.x, hy = h * shot.y;
    const push = after ? Math.exp(-after * 2.6) * Math.cos(after * 9) * 1.1 : 0;
    const drop = Math.min(after * after * 620, h - hy - 24);
    const e = 1 - (1 - fly) * (1 - fly);
    paint(hx, hy, push, {
      x: lerp(-w * .1, hx, e), y: lerp(h * 1.1, hy, e) - Math.sin(fly * Math.PI) * h * .12 + drop,
      r: lerp(w < 600 ? 60 : 92, w < 600 ? 18 : 26, e), spin: t < 1.6 ? t * 7 : 11.2
    });
    if (t < 3) raf = requestAnimationFrame(tick);
  }
  function shoot(x, y) {
    if (reduce.matches) return;
    cancelAnimationFrame(raf);
    shot = { start: performance.now(), x, y };
    raf = requestAnimationFrame(tick);
  }
  function resize() {
    const d = Math.min(devicePixelRatio || 1, 2);
    w = box.clientWidth; h = box.clientHeight;
    canvas.width = w * d; canvas.height = h * d;
    ctx.setTransform(d, 0, 0, d, 0, 0);
    paint();
  }
  new IntersectionObserver((e, io) => { if (e[0].isIntersecting) { io.disconnect(); shoot(narrow.matches ? .8 : .4, narrow.matches ? .07 : .16); } }, { rootMargin: '0px 0px -45% 0px' }).observe(box);
  return { shoot, resize };
})();

/* ---------- Wiadomość ---------- */
(() => {
  const form = $('second-coach-lead-form'), msg = $('msg');
  let edited = false;
  msg.addEventListener('input', () => { edited = true; });
  form.addEventListener('change', e => {
    if (e.target.name !== 'temat' || edited) return;
    const topic = e.target.value;
    const fit = topic.startsWith('szybsze') ? 'Najważniejsze' : topic.startsWith('rozwój') ? 'Najważniejszy' : 'Najważniejsza';
    msg.value = `${fit} jest dla mnie teraz ${topic}. Chcę zobaczyć, jak działa Second Coach.`;
  });
  form.addEventListener('reset', () => { edited = false; });
  document.addEventListener('sc:sent', () => goal.shoot(narrow.matches ? .8 : .25, narrow.matches ? .07 : .2));
})();

/* ---------- Menu ---------- */
(() => {
  const toggle = $('menu-switch'), nav = $('mobile-nav');
  toggle.hidden = false;
  const set = open => {
    nav.hidden = !open;
    toggle.setAttribute('aria-expanded', open);
    toggle.setAttribute('aria-label', open ? 'Zamknij menu' : 'Otwórz menu');
    toggle.querySelector('use').setAttribute('href', open ? '#i-cross' : '#i-menu');
  };
  toggle.addEventListener('click', () => set(nav.hidden));
  nav.addEventListener('click', () => set(false));
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && !nav.hidden) { set(false); toggle.focus(); } });
  matchMedia('(min-width:1001px)').addEventListener('change', () => set(false));
})();

/* ---------- Wspólna pętla: przewijanie, kursor, tablica w otwarciu ---------- */
(() => {
  const line = document.querySelector('.touchline'), scene = $('scene');
  let queued = false, visible = true, mx = 0, my = 0, tx = 0, ty = 0, loop = 0;
  const onScroll = () => {
    queued = false;
    line.style.setProperty('--p', clamp(scrollY / (document.documentElement.scrollHeight - innerHeight)).toFixed(4));
    if (visible && !reduce.matches) scene.style.setProperty('--sy', Math.min(scrollY, 900));
    story.update();
  };
  addEventListener('scroll', () => { if (!queued) { queued = true; requestAnimationFrame(onScroll); } }, { passive: true });
  const run = time => {
    mx += (tx - mx) * .06; my += (ty - my) * .06;
    scene.style.setProperty('--mx', mx.toFixed(3)); scene.style.setProperty('--my', my.toFixed(3));
    hero(time);
    loop = requestAnimationFrame(run);
  };
  const sync = () => { cancelAnimationFrame(loop); if (visible && !reduce.matches) loop = requestAnimationFrame(run); };
  if (matchMedia('(hover:hover)').matches) document.querySelector('.hero').addEventListener('pointermove', e => { tx = e.clientX / innerWidth * 2 - 1; ty = e.clientY / innerHeight * 2 - 1; });
  new IntersectionObserver(e => { visible = e[0].isIntersecting; sync(); }).observe(scene);
  const resize = () => { story.resize(); goal.resize(); onScroll(); };
  new ResizeObserver(resize).observe($('goal'));
  addEventListener('resize', resize);
  reduce.addEventListener('change', () => { sync(); resize(); board.play(); });
  resize();
})();
