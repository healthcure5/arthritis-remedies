/* Hingewell click and button tracking. Sends events to Google Analytics (the tag already on every page).
   It records which button or link was clicked and on which page. It never reads form fields, so no names
   or email addresses are sent. */
(function () {
  function send(name, params) {
    try {
      if (typeof gtag !== 'function') return;
      params = params || {};
      params.page_path = location.pathname;
      params.transport_type = 'beacon';
      gtag('event', name, params);
    } catch (e) {}
  }
  function clean(t) {
    return (t || '').replace(/\s+/g, ' ').trim().slice(0, 60);
  }

  document.addEventListener('click', function (e) {
    var el = e.target && e.target.closest ? e.target.closest('a, button') : null;
    if (!el) return;
    var text = clean(el.getAttribute('aria-label') || el.textContent);
    var href = el.getAttribute('href') || '';
    var p = { link_text: text };

    if (href.indexOf('mailto:') === 0) { send('email_click', p); return; }
    if (href.indexOf('tel:') === 0) { send('phone_click', p); return; }

    var url;
    try { url = new URL(href, location.href); } catch (x) { url = null; }
    if (url) {
      p.link_host = url.hostname;
      p.link_path = url.pathname;
      if (/\.(pdf|docx?|xlsx?|zip|mp3|mp4)$/i.test(url.pathname)) { send('file_download', p); return; }
      if (/whop\.com|payhip\.com|checkout/i.test(url.hostname + url.pathname)) { send('buy_click', p); return; }
      if (url.hostname && url.hostname !== location.hostname) { send('outbound_click', p); return; }
    }
    if (el.matches('.btn, .button, button, [class*="btn"], [class*="cta"]')) { send('button_click', p); }
  }, true);

  document.addEventListener('submit', function (e) {
    var f = e.target;
    if (!f || f.tagName !== 'FORM') return;
    send('form_submit', { form_id: f.id || (f.dataset && f.dataset.ml) || 'form' });
  }, true);

  var marks = { 50: false, 90: false };
  window.addEventListener('scroll', function () {
    var h = document.documentElement.scrollHeight - window.innerHeight;
    if (h <= 0) return;
    var pct = (window.scrollY / h) * 100;
    [50, 90].forEach(function (m) {
      if (!marks[m] && pct >= m) { marks[m] = true; send('scroll_depth', { percent: m }); }
    });
  }, { passive: true });
})();

/* Remembers where a visitor came from (the tag in the link, or the site that sent them) for up to 30 days,
   so the signup forms can save it with the subscriber. Only a short source label is stored in the browser.
   Dec 14: platform names are cleaned up (m.facebook.com, l.instagram.com, t.co and so on become one name),
   visits from inside the Facebook, Instagram and other apps are recognised even when the app hides where
   they came from, and the first place someone ever came from is kept too. */
(function () {
  var KEY = 'hc-src', FIRST = 'hc-first';
  var HOSTS = [
    [/(^|\.)facebook\.com$|^fb\.(com|me)$/, 'facebook'], [/(^|\.)instagram\.com$/, 'instagram'],
    [/(^|\.)youtube\.com$|^youtu\.be$/, 'youtube'], [/^t\.co$|(^|\.)(x|twitter)\.com$/, 'x'],
    [/(^|\.)pinterest\.[a-z.]+$|^pin\.it$/, 'pinterest'], [/(^|\.)reddit\.com$/, 'reddit'],
    [/(^|\.)threads\.(net|com)$/, 'threads'], [/(^|\.)tiktok\.com$/, 'tiktok'], [/(^|\.)bsky\.app$/, 'bluesky'],
    [/(^|\.)quora\.com$/, 'quora'], [/(^|\.)nextdoor\.com$/, 'nextdoor'], [/(^|\.)linkedin\.com$|^lnkd\.in$/, 'linkedin'],
    [/(^|\.)healthunlocked\.com$/, 'healthunlocked'], [/(^|\.)myrateam\.com$/, 'myrateam'], [/(^|\.)inspire\.com$/, 'inspire'],
    [/(^|\.)themighty\.com$/, 'themighty'], [/(^|\.)bezzy\.com$/, 'bezzy'], [/(^|\.)agingcare\.com$/, 'agingcare'],
    [/(^|\.)substack\.com$/, 'substack'], [/(^|\.)tumblr\.com$/, 'tumblr'], [/(^|\.)medium\.com$/, 'medium'],
    [/(^|\.)google\.[a-z.]+$/, 'google'], [/(^|\.)bing\.com$/, 'bing'], [/(^|\.)duckduckgo\.com$/, 'duckduckgo'],
    [/(^|\.)yahoo\.com$/, 'yahoo'], [/(^|\.)chatgpt\.com$|(^|\.)openai\.com$/, 'chatgpt'], [/(^|\.)perplexity\.ai$/, 'perplexity'],
    [/(^|\.)mail\.google\.com$|mailerlite|mlsend/, 'email']
  ];
  var ALIAS = { fb: 'facebook', ig: 'instagram', yt: 'youtube', twitter: 'x', pin: 'pinterest', tw: 'x' };
  function safe(v) { return (v || '').replace(/[^\w\s\-\/.:+]/g, '').trim().slice(0, 80); }
  function get(k) { try { var v = JSON.parse(localStorage.getItem(k) || 'null'); return v && (k === FIRST || Date.now() - v.t < 2592000000) ? v : null; } catch (e) { return null; } }
  function put(k, o) { try { o.t = Date.now(); localStorage.setItem(k, JSON.stringify(o)); } catch (e) {} }
  function host(h) { h = (h || '').toLowerCase().replace(/^www\./, ''); for (var i = 0; i < HOSTS.length; i++) if (HOSTS[i][0].test(h)) return HOSTS[i][1]; return h; }
  function inApp() {
    var ua = navigator.userAgent || '';
    if (/FBAN|FBAV|FB_IAB|FBIOS|FB4A/.test(ua)) return 'facebook';
    if (/Instagram/.test(ua)) return 'instagram';
    if (/Pinterest/.test(ua)) return 'pinterest';
    if (/musical_ly|TikTok|BytedanceWebview/.test(ua)) return 'tiktok';
    if (/Threads/.test(ua)) return 'threads';
    if (/Snapchat/.test(ua)) return 'snapchat';
    if (/LinkedInApp/.test(ua)) return 'linkedin';
    if (/Twitter/.test(ua)) return 'x';
    return '';
  }
  var found = null;
  try {
    var q = new URLSearchParams(location.search), s = safe(q.get('utm_source')).toLowerCase(), m = safe(q.get('utm_medium')), c = safe(q.get('utm_campaign'));
    s = ALIAS[s] || s;
    var ref = '';
    try { if (document.referrer) { var rh = new URL(document.referrer).hostname.replace(/^www\./, ''); if (rh && rh !== location.hostname.replace(/^www\./, '')) ref = host(rh); } } catch (x) {}
    if (s) found = { source: s + (m ? ' / ' + m : ''), campaign: c };
    else if (ref) found = { source: ref + ' / referral', campaign: '' };
    else if (inApp()) found = { source: inApp() + ' / in-app', campaign: '' };
    if (found && (s || !get(KEY))) put(KEY, found);
    if (found && !get(FIRST)) put(FIRST, { source: found.source, campaign: found.campaign });
  } catch (e) {}
  window.hcSource = function () {
    var v = get(KEY), f = get(FIRST);
    var out = v && v.source ? { source: v.source, campaign: v.campaign || '' } : { source: 'direct / unknown', campaign: '' };
    if (f && f.source && f.source !== out.source && !out.campaign) out.campaign = 'first: ' + f.source;
    return out;
  };
  try {
    var now = window.hcSource();
    if (typeof gtag === 'function') gtag('set', 'user_properties', { hw_source: now.source.split(' / ')[0].slice(0, 36) });
  } catch (e) {}
})();
