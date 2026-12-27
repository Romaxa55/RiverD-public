// Counts visits without cookies and without knowing who came: nothing is kept in the browser, the number of a visit lives
// until the page is closed. PostHog, servers in the EU; it drops the IP address and keeps the rough place only. The page
// works the same without it. "Do not track" and Global Privacy Control are respected.
(() => {
  const own = document.currentScript, key = own.dataset.key;
  if (!key || !/(^|\.)riverd\.org$/.test(location.hostname) || navigator.doNotTrack === '1' || navigator.globalPrivacyControl || navigator.webdriver) return;
  const bytes = crypto.getRandomValues(new Uint8Array(16)); let now = Date.now();
  for (let i = 5; i >= 0; i--) { bytes[i] = now % 256; now = Math.floor(now / 256); }
  bytes[6] = bytes[6] & 15 | 112; bytes[8] = bytes[8] & 63 | 128;
  const visit = [...bytes].map((b) => b.toString(16).padStart(2, '0')).join('').replace(/^(.{8})(.{4})(.{4})(.{4})/, '$1-$2-$3-$4-');
  const agent = navigator.userAgent, from = (() => { try { return document.referrer ? new URL(document.referrer).hostname : '$direct'; } catch { return '$direct'; } })();
  const os = /Android/.test(agent) ? 'Android' : /iPhone|iPad/.test(agent) ? 'iOS' : /Windows/.test(agent) ? 'Windows' : /Mac OS/.test(agent) ? 'Mac OS X' : /Linux/.test(agent) ? 'Linux' : 'Other';
  const mark = new URLSearchParams(location.search), marks = {};
  for (const name of ['utm_source', 'utm_medium', 'utm_campaign']) if (mark.get(name)) marks[name] = mark.get(name).slice(0, 60);
  const send = (event, more) => fetch('https://eu.i.posthog.com/i/v0/e/', { method: 'POST', keepalive: true, headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ api_key: key, event, distinct_id: visit, properties: { $process_person_profile: false, $session_id: visit, $host: location.hostname, $pathname: location.pathname,
      $current_url: location.origin + location.pathname, $referring_domain: from, $referrer: from === '$direct' ? from : `https://${from}/`, $os: os, $device_type: /Mobi|Android|iPhone/.test(agent) ? 'Mobile' : 'Desktop',
      $browser_language: navigator.language, page_language: document.documentElement.lang, ...marks, ...more } }) }).catch(() => {});
  send('$pageview', /^#join-/.test(location.hash) ? { invited: true } : {});
  document.addEventListener('click', (event) => {
    const link = event.target.closest && event.target.closest('a[href]'); if (!link) return;
    const file = link.href.match(/releases\/download\/(v[\d.]+)\/RiverD-(\w+)\./);
    if (file) send('download', { version: file[1], system: file[2] });
    else if (link.hostname && link.hostname !== location.hostname) send('leave', { to: link.hostname });
    else if (/^#\w+$/.test(link.getAttribute('href') || '')) send('window', { name: link.getAttribute('href').slice(1) });
  }, true);
})();
