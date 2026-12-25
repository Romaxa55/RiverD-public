// The button for the visitor's own system, and the version and the sizes of the latest release.
const REPO = 'Romaxa55/RiverD';
const agent = navigator.userAgent;
const own = /Android/.test(agent) ? 'android' : /iPhone|iPad/.test(agent) ? '' : /Windows/.test(agent) ? 'windows'
  : /Mac/.test(agent) ? 'macos' : /Linux/.test(agent) ? 'linux' : '';
const main = document.getElementById('main-button');
const row = own && document.querySelector(`[data-os="${own}"]`);
if (row) {
  row.classList.add('mine');
  main.href = row.querySelector('a').href;
  main.textContent = `${main.dataset.get} ${row.querySelector('h3').textContent}`;
}
fetch(`https://api.github.com/repos/${REPO}/releases/latest`).then((r) => (r.ok ? r.json() : null)).then((release) => {
  if (!release) return;
  const version = document.getElementById('version');
  version.textContent = release.tag_name;
  version.parentElement.hidden = false;
  for (const asset of release.assets) {
    const size = document.querySelector(`[data-file="${asset.name}"]`);
    if (size) size.textContent = ` ${Math.round(asset.size / 1048576)} ${size.dataset.unit}`;
  }
}).catch(() => {});
