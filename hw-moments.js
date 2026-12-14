/* Hingewell moments: one thing to try today, matched to what's hardest for the reader,
   plus a one-field email form for the free book that fits that moment.
   Used three ways:
   1. Start page picker:  <div id="hw-moments"></div>
   2. Any page:           <form class="hw-capture" data-gift="habits" data-moment="hero">...</form> (wired up here)
   3. Article pages:      <script src="/hw-moments.js" data-inline="nights" defer></script>
                          adds a matched free-book box after the third paragraph of <article>.
   No names or emails are ever sent to Google Analytics. */
(function () {
  var ML = 'https://assets.mailerlite.com/jsonp/2784798/forms/';
  var WORKER = 'https://hinge-forms.cgmandre.workers.dev';
  var GIFTS = {
    habits: { form: '204330418699241330', next: '/thank-you-book.html', title: '7 Bad Habits for Arthritis', line: 'The free book, with the audiobook. Seven everyday habits that keep joints stiff, and what to do instead.', subject: 'New signup for the free 7 Bad Habits for Arthritis guide' },
    parent: { form: '204884459487495465', next: '/thank-you.html', title: '7 Well-Meant Mistakes with a Parent Who Has Arthritis', line: 'The free book for sons and daughters: what to say instead, so help feels like help.', subject: 'New signup for the free parent guide' },
    money:  { form: '204884458702112027', next: '/thank-you.html', title: '7 Things Not to Buy for Arthritis', line: 'The free book that saves you money: what to skip, and what works instead.', subject: 'New signup for the free money guide' }
  };
  var M = {
    nights: { chip: 'Nights', h: 'Tonight: let the pillows take the weight.', steps: [
        'On your side, put a pillow between your knees. On your back, slide a small one under them.',
        'If pain wakes you, change position first. Then breathe in for 4 and out slowly for 6, three times.',
        'Keep a hot water bottle, or a heating pad that switches itself off, where you can reach it.'],
      more: ['/arthritis-pain-at-night.html', 'Why arthritis hurts more at night'], gift: 'habits', why: 'It includes the sleep habit that can make tomorrow’s pain worse.' },
    mornings: { chip: 'Mornings', h: 'Tomorrow: start before your feet touch the floor.', steps: [
        'Under the covers, point your toes, then pull them back. 5 times, then small ankle circles.',
        'Slide one heel up toward you and back down. 3 times each side, slowly.',
        'Then a warm shower before anything else. Warmth loosens what the night stiffened.'],
      more: ['/morning-joint-stiffness.html', 'Why joints are stiffest in the morning'], gift: 'habits', why: 'Seven habits that keep mornings stiff, each with a swap you can start tomorrow.' },
    hands: { chip: 'Hands', h: 'Today: warm them first, then open them.', steps: [
        'Rest your hands in a bowl of comfortably warm water for a few minutes.',
        'Then open your fingers wide and make a soft fist. 5 times, slowly, no squeezing.',
        'Do it again this evening. A little, often, does more than one big effort.'],
      more: ['/stiff-hands-in-the-morning.html', 'Stiff hands in the morning: what helps'], gift: 'habits', why: 'Seven habits that keep joints stiff, hands included, and what to do instead.' },
    stairs: { chip: 'Stairs and walking', h: 'Next time: up with the stronger leg, down with the sorer one.', steps: [
        'Going up, step first with your stronger leg. Going down, lead with the sorer one.',
        'Keep a hand on the rail and take each step at your own pace.',
        'Stronger thighs make stairs easier. Standing up from a chair 5 times, once a day, is a good start.'],
      more: ['/why-are-stairs-so-hard-with-arthritis.html', 'Why stairs get so hard, and what helps'], gift: 'habits', why: 'Seven habits that make walking harder than it needs to be, with a fix for each.' },
    waiting: { chip: 'Waiting to see a doctor', h: 'While you wait: make the appointment count.', steps: [
        'Start a short note today: what wakes you, what you can’t do anymore, and how long morning stiffness lasts.',
        'Add the date next to anything new, like a swollen joint or a bad week.',
        'A joint that turns hot, red and swollen, or comes with a fever, needs care today. Don’t wait for the appointment.'],
      more: ['/doctor-visit.html', 'Free Doctor Visit One-Pager, ready to print'], gift: 'habits', why: 'Seven things you can start at home while you wait.' },
    parent: { chip: 'Helping a parent', h: 'Today: ask one question, then listen.', steps: [
        'Ask what the hardest part of their day is, and let them answer without fixing it yet.',
        'Offer one small thing, like a pillow between the knees tonight, instead of a list.',
        'Check in tomorrow and ask how it went. Being asked is half the help.'],
      more: ['/parent-wont-do-their-exercises.html', 'When a parent won’t do their exercises'], gift: 'parent', why: 'What to say instead of the seven things that make a parent dig in.' }
  };

  function track(name, p) { try { if (typeof gtag === 'function') { p = p || {}; p.page_path = location.pathname; p.transport_type = 'beacon'; gtag('event', name, p); } } catch (e) {} }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  var css = '.hwm{max-width:1120px;margin:0 auto}.hwm-chips{display:flex;flex-wrap:wrap;gap:10px;margin:22px 0 6px}' +
    '.hwm-chip{font:600 17px/1.2 Inter,system-ui,sans-serif;padding:13px 18px;min-height:48px;border-radius:999px;border:2px solid #1E6670;background:#fff;color:#0B3B44;cursor:pointer}' +
    '.hwm-chip[aria-pressed="true"]{background:#1E6670;color:#fff}.hwm-chip:focus-visible{outline:3px solid #FFC56B;outline-offset:2px}' +
    '.hwm-panel{scroll-margin-top:96px;margin-top:18px;background:#fff;border:1px solid #DAE6E8;border-radius:16px;padding:24px;box-shadow:0 18px 40px -28px rgba(11,59,68,.45)}' +
    '.hwm-panel h3{font:700 24px/1.25 Inter,system-ui,sans-serif;color:#0B3B44;margin:0 0 14px}' +
    '.hwm-steps{list-style:none;counter-reset:s;margin:0;padding:0}.hwm-steps li{counter-increment:s;position:relative;padding:0 0 14px 46px;font-size:18px;line-height:1.5;color:#1E2A2C}' +
    '.hwm-steps li::before{content:counter(s);position:absolute;left:0;top:-2px;width:32px;height:32px;border-radius:50%;background:#EAF2F3;color:#0B3B44;font:700 16px/32px Inter,sans-serif;text-align:center}' +
    '.hwm-more{display:inline-block;margin:2px 0 4px;font-weight:600;color:#1E6670}' +
    '.hwm-gift{margin-top:20px;padding-top:20px;border-top:1px solid #DAE6E8}.hwm-gift p{margin:0 0 12px;font-size:17px;line-height:1.5;color:#455659}.hwm-gift b{color:#0B3B44}' +
    '.hw-capture{display:flex;flex-wrap:wrap;gap:10px;margin:0}.hw-capture label{flex-basis:100%;font-weight:600;font-size:16px}' +
    '.hw-capture input[type=email]{flex:1 1 220px;min-height:52px;font-size:18px;padding:12px 14px;border:2px solid #9DB5B9;border-radius:10px;background:#fff;color:#1E2A2C}' +
    '.hw-capture input[type=email]:focus{outline:3px solid #FFC56B;border-color:#1E6670}' +
    '.hw-capture button{flex:0 0 auto;min-height:52px;padding:0 22px;font:700 18px Inter,system-ui,sans-serif;border:0;border-radius:10px;background:#1E6670;color:#fff;cursor:pointer}' +
    '.hw-capture .hw-err{flex-basis:100%;width:100%;max-width:none;margin:0;color:#8A3A22;font-weight:600;font-size:16px}.hw-capture .hw-fine{flex-basis:100%;width:100%;max-width:none;margin:0;font-size:14.5px;color:#455659}' +
    '.hw-inline{margin:34px 0;padding:24px;border-radius:16px;background:#EAF2F3;border:1px solid #DAE6E8}.hw-inline .eye{margin:0 0 6px;font:700 13px/1 Inter,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#1E6670}' +
    '.hw-inline h2{margin:0 0 8px;font:700 22px/1.3 Inter,system-ui,sans-serif;color:#0B3B44}.hw-inline p{margin:0 0 14px}' +
    '@media(max-width:420px){.hw-capture button{flex:1 1 100%}}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);

  function formHTML(giftKey, moment, label) {
    return '<form class="hw-capture" data-gift="' + giftKey + '" data-moment="' + moment + '" novalidate>' +
      '<label for="hwe-' + moment + '">' + esc(label || 'Where should we send it?') + '</label>' +
      '<input id="hwe-' + moment + '" type="email" name="email" autocomplete="email" inputmode="email" placeholder="you@example.com" required>' +
      '<input type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true" style="display:none">' +
      '<button type="submit">Send it free</button>' +
      '<p class="hw-err" role="alert" hidden></p>' +
      '<p class="hw-fine">One click stops the emails. We never sell your email. <a href="/privacy.html">Privacy</a></p></form>';
  }

  function wire(f) {
    if (f.dataset.wired) return; f.dataset.wired = '1';
    var t0 = Date.now();
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var g = GIFTS[f.dataset.gift || 'habits'], moment = f.dataset.moment || 'form';
      var input = f.querySelector('input[type=email]'), err = f.querySelector('.hw-err');
      var email = (input.value || '').trim();
      if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) { err.textContent = 'Please check your email address so we know where to send it.'; err.hidden = false; input.focus(); return; }
      err.hidden = true;
      var hp = f.querySelector('[name=_honey]'); if (hp && hp.value) return;
      var btn = f.querySelector('button'); btn.disabled = true; btn.textContent = 'Sending…';
      var wait = Math.max(0, 1500 - (Date.now() - t0));
      setTimeout(function () {
        try { sessionStorage.setItem('ar-email', email); } catch (x) {}
        var ml = new URLSearchParams();
        ml.append('fields[email]', email); ml.append('ml-submit', '1'); ml.append('anticsrf', 'true');
        var src = 'direct / unknown';
        try { var hs = window.hcSource ? window.hcSource() : null; if (hs) { src = hs.source; ml.append('fields[signup_source]', hs.source); } } catch (x) {}
        ml.append('fields[signup_campaign]', /^(article-|start-)/.test(moment) ? moment : 'moment-' + moment);
        var note = new URLSearchParams();
        note.append('_subject', g.subject + ' (' + moment + ')'); note.append('email', email); note.append('Moment', moment); note.append('Page', location.pathname); note.append('Source', src);
        track('sign_up', { method: moment, gift: f.dataset.gift || 'habits' });
        track('generate_lead', { method: moment });
        var done = false;
        function go() { if (done) return; done = true; location.href = g.next; }
        try { fetch(WORKER, { method: 'POST', body: note, headers: { 'Accept': 'application/json' }, keepalive: true }).catch(function () {}); } catch (x) {}
        try { fetch(ML + g.form + '/subscribe', { method: 'POST', mode: 'no-cors', body: ml, keepalive: true }).then(go, go); } catch (x) { go(); }
        setTimeout(go, 4000);
      }, wait);
    });
  }

  /* 1. Start page picker */
  var host = document.getElementById('hw-moments');
  if (host) {
    var keys = Object.keys(M), chips = '';
    keys.forEach(function (k) { chips += '<button type="button" class="hwm-chip" aria-pressed="false" data-k="' + k + '">' + esc(M[k].chip) + '</button>'; });
    host.innerHTML = '<div class="hwm"><div class="hwm-chips" role="group" aria-label="What’s hardest right now">' + chips + '</div><div class="hwm-panel" id="hwm-panel" aria-live="polite" hidden></div></div>';
    var panel = host.querySelector('#hwm-panel');
    var pick = function (b, fromLink) {
      var k = b.dataset.k, m = M[k], g = GIFTS[m.gift];
      host.querySelectorAll('.hwm-chip').forEach(function (c) { c.setAttribute('aria-pressed', c === b ? 'true' : 'false'); });
      var li = ''; m.steps.forEach(function (s) { li += '<li>' + esc(s) + '</li>'; });
      panel.innerHTML = '<h3>' + esc(m.h) + '</h3><ol class="hwm-steps">' + li + '</ol>' +
        '<a class="hwm-more" href="' + m.more[0] + '">' + esc(m.more[1]) + ' →</a>' +
        '<div class="hwm-gift"><p><b>Want the next step too?</b> We’ll email you <b>' + esc(g.title) + '</b>, free. ' + esc(m.why) + '</p>' + formHTML(m.gift, k, 'Your email') + '</div>';
      panel.hidden = false; wire(panel.querySelector('form'));
      track('moment_pick', { moment: k, from_link: fromLink ? 1 : 0 });
      if (window.innerWidth < 760) { if (fromLink) { setTimeout(function () { panel.scrollIntoView({ behavior: 'auto', block: 'start' }); }, 60); } else { panel.scrollIntoView({ behavior: 'smooth', block: 'start' }); } }
    };
    host.addEventListener('click', function (e) { var b = e.target.closest('.hwm-chip'); if (b) pick(b, false); });
    /* Links can open a moment directly: start.html?m=nights (or #nights) */
    try {
      var want = new URLSearchParams(location.search).get('m') || location.hash.replace('#', '');
      if (want && M[want]) { var c0 = host.querySelector('.hwm-chip[data-k="' + want + '"]'); if (c0) { pick(c0, true); } }
    } catch (x) {}
  }

  /* 2. Any hand-placed capture forms */
  document.querySelectorAll('form.hw-capture').forEach(wire);

  /* 3. Article pages: a matched box after the third paragraph */
  var me = document.currentScript || document.querySelector('script[data-inline]');
  var k2 = me && me.getAttribute('data-inline');
  var EXTRA = { general: { gift: 'habits', why: GIFTS.habits.line }, money: { gift: 'money', why: GIFTS.money.line } };
  if (k2 && (M[k2] || EXTRA[k2])) {
    var art = document.querySelector('article'); var ps = art ? art.querySelectorAll(':scope > p') : [];
    if (ps.length >= 3) {
      var m2 = M[k2] || EXTRA[k2], g2 = GIFTS[m2.gift], box = document.createElement('aside');
      box.className = 'hw-inline'; box.setAttribute('aria-label', 'Free book');
      box.innerHTML = '<p class="eye">Free, by email</p><h2>' + esc(g2.title) + '</h2><p>' + esc(m2.why) + (m2.gift === 'habits' && M[k2] ? ' Comes with the audiobook.' : '') + '</p>' + formHTML(m2.gift, 'article-' + k2, 'Where should we send it?');
      ps[2].parentNode.insertBefore(box, ps[2].nextSibling);
      wire(box.querySelector('form'));
    }
  }
})();
