// The site as a game: one screen at a time, a menu for the keys, a car radio. Without this script - a plain page.
const $ = (id) => document.getElementById(id);
const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
const kept = (key, value) => {
  try { return value === undefined ? localStorage.getItem(key) : localStorage.setItem(key, value); } catch { return null; }
};

// --- Sounds: made here, nothing to load ---
let ears = null;
const sounds = $('sounds');
sounds.checked = kept('sounds') !== 'off';
sounds.addEventListener('change', () => kept('sounds', sounds.checked ? 'on' : 'off'));
function noise(seconds, from, to, level) {
  if (!ears || !sounds.checked) return;
  const size = Math.floor(ears.sampleRate * seconds), buffer = ears.createBuffer(1, size, ears.sampleRate), data = buffer.getChannelData(0);
  for (let i = 0; i < size; i++) data[i] = (Math.random() * 2 - 1) * Math.sin(Math.PI * i / size);
  const source = ears.createBufferSource(), filter = ears.createBiquadFilter(), gain = ears.createGain(), now = ears.currentTime;
  source.buffer = buffer; filter.type = 'bandpass'; filter.Q.value = 1.2; gain.gain.value = level;
  filter.frequency.setValueAtTime(from, now); filter.frequency.exponentialRampToValueAtTime(to, now + seconds);
  source.connect(filter).connect(gain).connect(ears.destination); source.start();
}
function click(pitch) {
  if (!ears || !sounds.checked) return;
  const tone = ears.createOscillator(), gain = ears.createGain(), now = ears.currentTime;
  tone.type = 'triangle'; tone.frequency.setValueAtTime(pitch, now); tone.frequency.exponentialRampToValueAtTime(pitch / 3, now + .06);
  gain.gain.setValueAtTime(.12, now); gain.gain.exponentialRampToValueAtTime(.0001, now + .07);
  tone.connect(gain).connect(ears.destination); tone.start(); tone.stop(now + .08);
}

// --- The radio: on from the first press, unless it was turned off here before ---
const SONGS = [
  ['Manhunt on 5th Avenue', 'manhunt-5th-avenue', 8],
  ["Cruisin' F Major", 'cruisin-f-major', 17],
  ['Smoky Night Cruise', 'smoky-night', 26],
  ['Pursuit in A Minor', 'pursuit-a-minor', 35],
  ['Dusk on the Causeway', 'dusk-on-the-causeway', 44],
  ['Downtown Pursuit', 'downtown-pursuit', 53],
  ['Beach Boulevard Cruise', 'beach-boulevard', 62],
  ['Chase Momentum', 'chase-momentum', 71],
  ['Dusk Patrol', 'dusk-patrol', 80],
  ['Sunny Afternoon Cruise', 'sunny-afternoon', 89],
];
const radio = document.querySelector('.radio'), power = $('power'), player = new Audio();
let song = 0, wanted = kept('radio') !== 'off', video = false;
player.preload = 'none'; player.volume = .45;
radio.hidden = false;
function tune(to) {
  song = (to + SONGS.length) % SONGS.length;
  $('song').textContent = SONGS[song][0];
  document.querySelector('.dial i').style.transform = `translateX(${SONGS[song][2]}%)`;
  player.src = `${radio.dataset.media}${SONGS[song][1]}.mp3`;
}
function air() {
  if (wanted && !video && ears) player.play().catch(() => {}); else player.pause();
  power.setAttribute('aria-pressed', String(wanted));
  power.setAttribute('aria-label', wanted ? power.dataset.off : power.dataset.on);
}
tune(0); air();
player.addEventListener('ended', () => { tune(song + 1); air(); });
power.addEventListener('click', () => { wanted = !wanted || player.paused; kept('radio', wanted ? 'on' : 'off'); click(300); air(); });
$('next').addEventListener('click', () => { noise(.35, 900, 3800, .25); wanted = true; kept('radio', 'on'); tune(song + 1); air(); });
const wake = (event) => {
  if (ears) return;
  ears = new (window.AudioContext || window.webkitAudioContext)();
  if (!event.target.closest || !event.target.closest('.radio')) air();
};
addEventListener('pointerup', wake, true); addEventListener('keydown', wake, true);
document.addEventListener('visibilitychange', () => { if (document.hidden) player.pause(); else air(); });
const trailer = document.querySelector('#trailer video');
trailer.addEventListener('play', () => { video = true; air(); });
// The set's lamp burns and its knobs turn while the film runs.
for (const now of ['play', 'pause', 'ended']) trailer.addEventListener(now, () => trailer.parentElement.classList.toggle('playing', !trailer.paused));
for (const end of ['pause', 'ended']) trailer.addEventListener(end, () => { video = false; air(); });

// --- The modes' clips: silent, fetched and run only while their screen is open; a press stops one or starts it ---
const clips = [...document.querySelectorAll('.clip')].map((box) => {
  const film = box.querySelector('video'), button = box.querySelector('button');
  const run = () => { if (!film.src) film.src = film.dataset.src; film.play().catch(() => {}); };
  for (const now of ['play', 'pause']) film.addEventListener(now, () => box.classList.toggle('playing', !film.paused));
  button.addEventListener('click', () => { if (film.paused) run(); else film.pause(); });
  return { film, run };
});
function screenClips(on) { for (const { film, run } of clips) if (on && !still) run(); else film.pause(); }

// --- Screens. On a wide window the menu stays and the others open over its cover; elsewhere one at a time ---
const wide = matchMedia('(min-width: 900px) and (min-height: 560px) and (min-aspect-ratio: 5/4)');
const names = [...document.querySelectorAll('.screen')].map((s) => s.id);
const tabs = [...document.querySelectorAll('.bar nav a')], order = tabs.map((a) => a.hash.slice(1));
const items = [...document.querySelectorAll('.deck li a')], wipe = document.querySelector('.wipe');
let current = '', goal = '', turning = 0;
function show(name) {
  current = name;
  document.body.classList.toggle('in-menu', wide.matches || name === 'menu');
  document.body.classList.toggle('open', wide.matches && name !== 'menu');
  for (const id of names) $(id).classList.toggle('on', id === name || (wide.matches && id === 'menu'));
  for (const a of items) { if (a.hash === `#${name}`) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); }
  for (const tab of tabs) tab.classList.toggle('on', tab.hash === `#${name}`);
  if (name !== 'trailer') trailer.pause();
  screenClips(name === 'online');
  crashing(name === 'crash');
  const tab = tabs.find((a) => a.hash === `#${name}`), row = tab && tab.parentElement;
  if (row) row.scrollLeft = tab.offsetLeft - (row.clientWidth - tab.offsetWidth) / 2;
  scrollTo(0, 0);
  $(name).scrollTop = 0;
}
// A friend's link, #join-ABCDE: only five letters the game itself gives to rooms are taken from it.
function invited() {
  const code = (/^#join-([A-HJ-NP-Z]{5})$/i.exec(location.hash) || [])[1];
  if (!code || !$('join')) return false;
  document.querySelector('.code b').textContent = code.toUpperCase();
  const into = document.querySelector('.into a');
  if (into) into.href = `riverd://join/${code.toUpperCase()}`;
  return true;
}
const copy = document.querySelector('#join button');
if (copy) copy.addEventListener('click', () => {
  const code = document.querySelector('.code b'); copy.dataset.ask ||= copy.textContent;
  navigator.clipboard.writeText(code.textContent).then(() => { copy.textContent = copy.dataset.done; setTimeout(() => { copy.textContent = copy.dataset.ask; }, 2000); },
    () => getSelection().selectAllChildren(code));
});
function go() {
  const asked = location.hash.slice(1), name = invited() ? 'join' : asked !== 'join' && names.includes(asked) ? asked : 'menu';
  if (name === goal) return;
  const first = !goal, back = name === 'menu';
  goal = name;
  clearTimeout(turning);
  const land = () => { show(name); if (!first) (back ? items[chosen] : $(name)).focus({ preventScroll: true }); };
  if (first || still) { land(); return; }
  noise(.5, back ? 2600 : 500, back ? 500 : 2600, .4);
  if (wide.matches) { land(); return; }
  wipe.className = 'wipe';
  void wipe.offsetWidth;
  wipe.className = back ? 'wipe go back' : 'wipe go';
  turning = setTimeout(land, 300);
}
addEventListener('hashchange', go);
wide.addEventListener('change', () => { show(current); for (const pick of picks.values()) pick.look(pick.at); });
// The site's own pages, opened here as windows. The address changes without a jump: a file on its way is not cut off.
function open(name) { if (location.hash !== `#${name}`) history.pushState(null, '', `#${name}`); go(); }
for (const link of document.querySelectorAll('[data-open]')) {
  link.href = `#${link.dataset.open}`;
  link.removeAttribute('target');
}
history.scrollRestoration = 'manual';
let chosen = 0;
function choose(i, sound = true) {
  i = (i + items.length) % items.length;
  if (sound && i !== chosen) click(520);
  chosen = i;
  items.forEach((a, n) => a.classList.toggle('on', n === i));
}
items.forEach((a, i) => { a.addEventListener('pointerenter', () => choose(i)); a.addEventListener('focus', () => choose(i)); });
choose(0, false);

// Lists where one thing shows at a time: the city's tales, the short answers, the systems.
const picks = new Map([...document.querySelectorAll('.picks')].map((list) => {
  const rows = [...list.children], pick = { at: 0 };
  pick.look = (i) => {
    if (i !== pick.at) click(430);
    pick.at = (i + rows.length) % rows.length;
    rows.forEach((li, n) => { li.classList.toggle('on', n === pick.at); const button = li.querySelector('button');
      // On a narrow screen the tales and the answers all lie open: nothing to unfold.
      if (list.matches('.systems') || wide.matches) button.setAttribute('aria-expanded', String(n === pick.at)); else button.removeAttribute('aria-expanded');
    });
  };
  rows.forEach((li, i) => li.querySelector('button').addEventListener('click', () => pick.look(i)));
  pick.look(0);
  return [list.closest('.screen').id, pick];
}));
const systems = picks.get('install');
if (systems) {
  const agent = navigator.userAgent, mine = /Android/.test(agent) ? 'android' : /Windows/.test(agent) ? 'windows' : /Mac OS/.test(agent) ? 'macos' : /Linux/.test(agent) ? 'linux' : '';
  systems.look(Math.max(0, [...document.querySelectorAll('.systems > li')].findIndex((li) => li.dataset.system === mine)));
}

for (const link of document.querySelectorAll('[data-look]')) link.addEventListener('click', () => systems.look([...document.querySelectorAll('.systems > li')].findIndex((li) => li.dataset.system === link.dataset.look)));

// --- The early version: the file is coming, now the way to that system's steps ---
for (const get of document.querySelectorAll('.gets a:not([data-look])')) get.addEventListener('click', () => {
  const how = get.closest('.early').querySelector('[data-went]');
  how.textContent = `${how.dataset.went} ${get.firstChild.textContent}`;
  systems.look([...document.querySelectorAll('.systems > li')].findIndex((li) => li.dataset.system === get.dataset.system));
  open('install');
});

// --- The crash test: a speed is picked, the car hits the block, then it can be turned round, 48 pictures a circle ---
const speed = $('speed'), TURN = 48, FRONT = 6;  // the picture the circle starts from, the one the page has anyway
const hits = [...document.querySelectorAll('.shots figure')].map((shot) => {
  const frame = shot.querySelector('.frame'), film = frame.querySelector('video'), canvas = frame.querySelector('canvas'), paint = canvas.getContext('2d');
  const home = `${radio.dataset.media}crash/`, name = shot.dataset.speed, hit = { shot, frame, name, at: FRONT };
  let ring = null, bang = null, source = null, spin = 0, held = null;
  const ready = (image) => image && image.complete && image.naturalWidth;
  const draw = () => {
    const image = ring && ring[((Math.round(hit.at) % TURN) + TURN) % TURN];
    if (!ready(image)) return;
    paint.drawImage(image, 0, 0, canvas.width, canvas.height); frame.classList.add('turned');
  };
  hit.load = () => {
    ring ||= Array.from({ length: TURN }, (_, i) => { const image = new Image(); image.onload = () => { if (held && i === ((Math.round(hit.at) % TURN) + TURN) % TURN) draw(); }; image.src = `${home}${name}/${String(i).padStart(2, '0')}.webp`; return image; });
  };
  // Once round by itself, so that it is seen that it turns; the first touch stops it.
  hit.show = () => {
    cancelAnimationFrame(spin);
    if (still) return;
    hit.load();
    let last = 0, gone = 0;
    const step = (now) => {
      if (!frame.isConnected || current !== 'crash') return;
      if (!ring.every((image) => image.complete)) last = now;
      else { const by = Math.min(now - (last || now), 50) / 7000 * TURN; last = now; gone += by; hit.at += by; draw(); }
      if (gone < TURN) spin = requestAnimationFrame(step); else { hit.at = FRONT; draw(); }
    };
    spin = requestAnimationFrame(step);
  };
  hit.turn = (by) => { clearTimeout(settle); cancelAnimationFrame(spin); if (frame.classList.contains('film')) hit.stop(); hit.load(); hit.at += by; frame.classList.add('held'); draw(); };
  const hush = () => { if (source) { source.stop(); source = null; } };
  hit.stop = () => { cancelAnimationFrame(spin); hush(); frame.classList.remove('film'); if (film) film.pause(); };
  hit.ready = () => { hit.stop(); hit.at = FRONT; frame.classList.remove('turned'); if (film && !still) { film.poster ||= `${home}road.webp`; if (film.src) film.currentTime = 0; frame.classList.add('film'); } };
  hit.run = () => {
    if (!film || still) { hit.show(); return; }
    hit.ready();
    if (!film.src) film.src = film.dataset.src;
    bang ||= fetch(`${home}hit-${name}.m4a`).then((file) => file.arrayBuffer()).catch(() => null);
    // A phone saving its battery may refuse to play: then the car to turn is shown at once.
    film.play().catch((error) => { if (error.name !== 'AbortError' && frame.classList.contains('film')) { hit.stop(); hit.show(); } });
  };
  if (film) {
    film.addEventListener('playing', async () => {
      hit.load(); hush();
      const file = ears && sounds.checked && await bang, sound = file && await ears.decodeAudioData(file.slice(0)).catch(() => null);
      const wait = 1 - film.currentTime;  // the first second is the way to the block
      if (!sound || film.paused || wait < -.15) return;
      const gain = ears.createGain(); gain.gain.value = .8;
      hush(); source = ears.createBufferSource(); source.buffer = sound; source.connect(gain).connect(ears.destination); source.start(ears.currentTime + Math.max(wait, 0));
    });
    film.addEventListener('waiting', hush);
    film.addEventListener('ended', () => { hit.stop(); hit.show(); });
    film.addEventListener('error', () => { if (film.src && frame.classList.contains('film')) { hit.stop(); hit.show(); } });
    frame.querySelector('.again').addEventListener('click', () => { speed.focus({ preventScroll: true }); hit.run(); });
  }
  frame.addEventListener('pointerdown', (event) => { if (event.button || event.target.closest('button')) return; held = { x: event.clientX, at: null }; hit.load(); });
  frame.addEventListener('pointermove', (event) => {
    if (held && !event.buttons) held = null;  // let go outside the picture
    if (!held) return;
    if (held.at === null) {
      if (Math.abs(event.clientX - held.x) < 6) return;
      frame.setPointerCapture(event.pointerId); hit.turn(0); held.at = hit.at; held.x = event.clientX;
    }
    hit.turn(held.at + (event.clientX - held.x) / frame.clientWidth * TURN - hit.at);
  });
  for (const end of ['pointerup', 'pointercancel']) frame.addEventListener(end, () => { held = null; });
  frame.addEventListener('dragstart', (event) => event.preventDefault());
  return hit;
});
let settle = 0;
function drive(i, quiet) {
  speed.value = i;
  hits.forEach((hit, n) => { hit.shot.classList.toggle('on', n === +speed.value); if (n !== +speed.value) hit.stop(); });
  const hit = hits[speed.value];
  speed.setAttribute('aria-valuetext', hit.shot.querySelector('figcaption').textContent);
  speed.style.setProperty('--done', `${speed.value / speed.max * 100}%`);
  clearTimeout(settle);
  if (quiet) return;
  click(300 + speed.value * 90);
  hit.ready();
  settle = setTimeout(hit.run, 250);  // a slider on its way past a speed does not fetch it
}
// The window opens on the car whole, going round once; closed, everything in it stops.
function crashing(on) {
  clearTimeout(settle);
  if (on && +speed.value === 0) hits[0].show();
  else if (!on) for (const hit of hits) hit.stop();
}
document.addEventListener('visibilitychange', () => { if (document.hidden) crashing(false); });
speed.addEventListener('input', () => drive(speed.value));
document.querySelectorAll('.speed i span').forEach((mark, i) => mark.addEventListener('click', (event) => { event.preventDefault(); if (i !== +speed.value) drive(i); speed.focus(); }));
drive(0, true);

addEventListener('keydown', (event) => {
  if (event.ctrlKey || event.metaKey || event.altKey || event.target.closest('video, input:not(#speed)')) return;
  const step = { ArrowDown: 1, ArrowUp: -1 }[event.key], turn = { KeyE: 1, KeyQ: -1 }[event.code];
  if (event.key === 'Escape' && current !== 'menu') location.hash = 'menu';
  else if (current === 'menu' && step) { event.preventDefault(); items[(chosen + step + items.length) % items.length].focus({ preventScroll: true }); }
  else if (picks.has(current) && (current === 'install' ? !step && /^Arrow/.test(event.key) : wide.matches && (step || /^Arrow/.test(event.key)))) {
    event.preventDefault();
    picks.get(current).look(picks.get(current).at + (step || (event.key === 'ArrowRight' ? 1 : -1)));
  }
  else if (current === 'crash' && event.target !== speed && /^Arrow(Left|Right)$/.test(event.key)) {
    event.preventDefault();
    const to = Math.min(speed.max, Math.max(0, +speed.value + (event.key === 'ArrowRight' ? 1 : -1)));
    if (to !== +speed.value) drive(to);
  }
  else if (current === 'crash' && /^Key[AD]$/.test(event.code)) { event.preventDefault(); hits[speed.value].turn(event.code === 'KeyD' ? 1 : -1); }
  else if (order.includes(current) && turn) location.hash = order[(order.indexOf(current) + turn + order.length) % order.length];
});
go();

// --- The cover lives: its smoke rolls (the picture's own pixels carried along inside smoke.png), the beacons on the police
// cars turn. The rest of the cover is left alone ---
const smoke = document.querySelector('.cover canvas'), cover = document.querySelector('.cover img');
const gl = !still && smoke.getContext('webgl', { alpha: true, premultipliedAlpha: true, antialias: false, powerPreference: 'low-power' });
if (gl) {
  const make = (type, text) => { const part = gl.createShader(type); gl.shaderSource(part, text); gl.compileShader(part); return part; };
  const program = gl.createProgram();
  gl.attachShader(program, make(gl.VERTEX_SHADER, 'attribute vec2 a; varying vec2 v; void main() { v = vec2(a.x * .5 + .5, .5 - a.y * .5); gl_Position = vec4(a, 0., 1.); }'));
  gl.attachShader(program, make(gl.FRAGMENT_SHADER, `
    precision highp float;
    varying vec2 v; uniform sampler2D cover, mask; uniform float time;
    float hash(vec2 p) { p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
    float noise(vec2 p) {
      vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f);
      return mix(mix(hash(i), hash(i + vec2(1, 0)), f.x), mix(hash(i + vec2(0, 1)), hash(i + vec2(1, 1)), f.x), f.y);
    }
    float puffs(vec2 p) { return noise(p) * .55 + noise(p * 2.1 + 7.3) * .3 + noise(p * 4.3 + 3.1) * .15; }
    // Pixels of the 1600 x 900 cover: away from the wheels along the road, then up, turning over as it goes.
    vec2 wind(vec2 p) {
      float up = smoothstep(700., 520., p.y);
      vec2 on = mix(vec2(1., -.35), vec2(.45, -.8), up) * mix(1., .6, up);
      vec2 q = p / 46. - on * time * .55;
      float n = puffs(q), dx = puffs(q + vec2(.12, 0.)) - n, dy = puffs(q + vec2(0., .12)) - n;
      return on + vec2(dy, -dx) * 9.;
    }
    // A lamp going round under its red dome (middle, half its size): the beam crosses the dome, the light falls about it.
    void lamp(vec2 p, vec2 middle, vec2 dome, float start, inout vec3 light, inout float dark) {
      float turn = time * 5.8 + start, facing = max(cos(turn), 0.);
      vec2 d = abs(p - middle) / dome;
      float inside = (1. - smoothstep(.8, 1.08, d.x)) * (1. - smoothstep(.75, 1.15, d.y));
      dark = max(dark, inside * (.86 - .6 * facing));
      vec2 beam = (p - middle - vec2(dome.x * .72 * sin(turn), 0.)) / vec2(8., 5.);
      light += vec3(1., .62, .38) * exp(-dot(beam, beam)) * facing * inside * 1.3;
      light += vec3(.9, .07, .03) * inside * facing * .45;
      float far = length((p - middle) * vec2(.8, 1.)) / 50.;
      light += vec3(1., .12, .05) * pow(max(1. - far, 0.), 2.2) * facing * facing * .6;
    }
    void main() {
      vec2 size = vec2(1600., 900.), p = v * size;
      vec3 light = vec3(0.); float dark = 0.;
      lamp(p, vec2(412.5, 497.), vec2(17., 6.5), 0., light, dark);
      lamp(p, vec2(466., 497.), vec2(21., 6.5), 3.14, light, dark);
      lamp(p, vec2(987.5, 499.), vec2(21., 7.), 1.9, light, dark);
      lamp(p, vec2(1045., 500.), vec2(19., 7.), 5.04, light, dark);
      float here = texture2D(mask, v).r;
      if (here < .004) { gl_FragColor = vec4(vec3(.3, .02, .02) * dark + light, dark); return; }
      vec2 flow = wind(p) * 34.;
      vec4 sum = vec4(texture2D(cover, v).rgb, 1.) * .02;
      for (int i = 0; i < 3; i++) {
        float phase = fract(time / 3.6 + float(i) / 3. + noise(p / 90.) * .35), share = sin(phase * 3.14159);
        vec2 from = (p - flow * (phase - .5)) / size;
        sum += vec4(texture2D(cover, from).rgb, 1.) * share * share * smoothstep(.1, .7, texture2D(mask, from).r);
      }
      vec3 colour = sum.rgb / sum.a;
      vec2 q = p / 38. - vec2(.8, -.7) * time * .9;
      colour *= 1. + (puffs(q) - puffs(q + vec2(-.35, -.35))) * .55;
      gl_FragColor = vec4(colour * here + light, here);
    }`));
  gl.linkProgram(program); gl.useProgram(program);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0); gl.bindAttribLocation(program, 0, 'a'); gl.vertexAttribPointer(gl.getAttribLocation(program, 'a'), 2, gl.FLOAT, false, 0, 0);
  const place = (name) => gl.getUniformLocation(program, name), time = place('time');
  gl.uniform1i(place('cover'), 0); gl.uniform1i(place('mask'), 1);
  const upload = (unit, image) => {
    gl.activeTexture(gl.TEXTURE0 + unit); gl.bindTexture(gl.TEXTURE_2D, gl.createTexture());
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, image);
    for (const [key, value] of [[gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE], [gl.TEXTURE_MIN_FILTER, gl.LINEAR]]) gl.texParameteri(gl.TEXTURE_2D, key, value);
  };
  const outline = new Image();
  outline.src = smoke.dataset.mask;
  Promise.all([cover.decode(), outline.decode()]).then(() => {
    upload(0, cover); upload(1, outline);
    // Only the smoke and the two cars' roofs are ever drawn, thirty times a second, and only while they are looked at.
    const parts = [[596, 112, 372, 332], [340, 340, 205, 122], [905, 335, 220, 127]];
    gl.viewport(0, 0, 1600, 900); gl.enable(gl.SCISSOR_TEST);
    let last = 0;
    const roll = (now) => {
      requestAnimationFrame(roll);
      if (now - last < 32 || current !== 'menu' || gl.isContextLost()) return;
      last = now;
      gl.uniform1f(time, now / 1000 % 3600);
      for (const part of parts) { gl.scissor(...part); gl.drawArrays(gl.TRIANGLES, 0, 3); }
    };
    requestAnimationFrame(roll);
  }).catch(() => {});
}

// --- The first time: the cover and the game's own loading bar, while the page is still coming ---
const body = document.body;
let seen = still || current !== 'menu';
try { seen = seen || sessionStorage.getItem('seen'); sessionStorage.setItem('seen', '1'); } catch { seen = true; }
if (!seen) {
  body.classList.add('booting');
  const bar = document.querySelector('.loading'), began = performance.now();
  let loaded = document.readyState === 'complete', skip = false;
  addEventListener('load', () => { loaded = true; });
  for (const kind of ['pointerdown', 'keydown']) addEventListener(kind, () => { skip = true; }, { once: true });
  const tick = (now) => {
    const time = Math.min((now - began) / 1400, 1), done = skip || now - began > 5000 ? 1 : loaded ? time : Math.min(time, .85);
    bar.style.setProperty('--done', `${done * 100}%`);
    bar.querySelector('b').textContent = `${Math.round(done * 100)} %`;
    if (done < 1) { requestAnimationFrame(tick); return; }
    body.classList.remove('booting'); body.classList.add('booted');
    items[0].focus({ preventScroll: true });
  };
  requestAnimationFrame(tick);
}
