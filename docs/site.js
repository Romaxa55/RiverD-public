// The site as a game: one screen at a time, a menu for the keys, a car radio. Without this script - a plain page.
const REPO = 'Romaxa55/RiverD';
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
const SONGS = [['Manhunt on 5th Avenue', 'manhunt-5th-avenue', 18], ["Cruisin' F Major", 'cruisin-f-major', 47], ['Smoky Night Cruise', 'smoky-night', 79]];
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
const trailer = document.querySelector('video');
trailer.addEventListener('play', () => { video = true; air(); });
for (const end of ['pause', 'ended']) trailer.addEventListener(end, () => { video = false; air(); });

// --- Screens ---
const names = [...document.querySelectorAll('.screen')].map((s) => s.id);
const tabs = [...document.querySelectorAll('.bar nav a')], order = tabs.map((a) => a.hash.slice(1));
const items = [...document.querySelectorAll('.deck li a')], wipe = document.querySelector('.wipe');
let current = '';
function show(name) {
  current = name;
  document.body.classList.toggle('in-menu', name === 'menu');
  for (const id of names) $(id).classList.toggle('on', id === name);
  for (const tab of tabs) tab.classList.toggle('on', tab.hash === `#${name}`);
  if (name !== 'trailer') trailer.pause();
  const tab = tabs.find((a) => a.hash === `#${name}`), row = tab && tab.parentElement;
  if (row) row.scrollLeft = tab.offsetLeft - (row.clientWidth - tab.offsetWidth) / 2;
  scrollTo(0, 0);
}
function go() {
  const name = names.includes(location.hash.slice(1)) ? location.hash.slice(1) : 'menu';
  if (name === current) return;
  if (!current || still) { show(name); return; }
  const back = name === 'menu';
  noise(.5, back ? 2600 : 500, back ? 500 : 2600, .4);
  wipe.className = 'wipe';
  void wipe.offsetWidth;
  wipe.className = back ? 'wipe go back' : 'wipe go';
  setTimeout(() => { show(name); if (name !== 'menu') $(name).focus({ preventScroll: true }); else items[chosen].focus({ preventScroll: true }); }, 300);
}
addEventListener('hashchange', go);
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

const places = [...document.querySelectorAll('.places li')];
let place = 0;
function look(i) {
  if (i !== place) click(430);
  place = (i + places.length) % places.length;
  places.forEach((li, n) => li.classList.toggle('on', n === place));
}
places.forEach((li, i) => li.querySelector('button').addEventListener('click', () => look(i)));
look(0);

addEventListener('keydown', (event) => {
  if (event.ctrlKey || event.metaKey || event.altKey || event.target.closest('video, input')) return;
  const step = { ArrowDown: 1, ArrowUp: -1 }[event.key], turn = { KeyE: 1, KeyQ: -1 }[event.code];
  if (event.key === 'Escape' && current !== 'menu') location.hash = 'menu';
  else if (current === 'menu' && step) { event.preventDefault(); items[(chosen + step + items.length) % items.length].focus({ preventScroll: true }); }
  else if (current === 'city' && step) { event.preventDefault(); look(place + step); }
  else if (current !== 'menu' && turn) location.hash = order[(order.indexOf(current) + turn + order.length) % order.length];
});
go();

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

// --- The visitor's own system first; the version and the sizes of the latest release ---
const agent = navigator.userAgent;
const own = /Android/.test(agent) ? 'android' : /iPhone|iPad/.test(agent) ? '' : /Windows/.test(agent) ? 'windows'
  : /Mac/.test(agent) ? 'macos' : /Linux/.test(agent) ? 'linux' : '';
const row = own && document.querySelector(`[data-os="${own}"]`);
if (row) { row.classList.add('mine'); row.parentElement.prepend(row); }
fetch(`https://api.github.com/repos/${REPO}/releases/latest`).then((r) => (r.ok ? r.json() : null)).then((release) => {
  if (!release) return;
  const version = $('version');
  version.textContent = release.tag_name;
  version.parentElement.hidden = false;
  for (const asset of release.assets) {
    const size = document.querySelector(`[data-file="${asset.name}"]`);
    if (size) size.textContent = ` ${Math.round(asset.size / 1048576)} ${size.dataset.unit}`;
  }
}).catch(() => {});
