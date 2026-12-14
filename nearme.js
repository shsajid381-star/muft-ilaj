/* Muft Ilaj: "Near me" hospital finder.
   Location stays in the browser: no server call, no tracking, no API key.
   nearme.json (built by hosting/nearme/build_nearme.py) loads only after a tap. */
(function () {
  'use strict';
  var SRC = document.currentScript && document.currentScript.src;
  var JSON_URL = SRC ? new URL('nearme.json', SRC).href : 'nearme.json';
  var GUIDE_BASE = SRC ? new URL('guides/', SRC).href : 'guides/';
  var data = null, here = null, place = '', filt = 'all', shown = 10, box = null, lastBtn = null;

  var TX = {
    btn: ['Hospitals near me', 'میرے قریب ہسپتال', 'Mere qareeb hospital'],
    title: ['Hospitals near you', 'آپ کے قریب ہسپتال', 'Aap ke qareeb hospital'],
    asking: ['Asking your phone for your location. Tap "Allow" when it asks.', 'آپ کے فون سے لوکیشن مانگی جا رہی ہے۔ پوچھے تو "Allow" دبائیں۔', 'Aap ke phone se location maangi ja rahi hai. Poochay to "Allow" dabayein.'],
    loading: ['Finding hospitals…', 'ہسپتال ڈھونڈ رہے ہیں…', 'Hospital dhoond rahe hain…'],
    privacy: ['Your location stays on your phone. We do not send or save it.', 'آپ کی لوکیشن صرف آپ کے فون میں رہتی ہے، ہم اسے کہیں نہیں بھیجتے۔', 'Aap ki location sirf aap ke phone mein rehti hai, hum isay kahin nahi bhejte.'],
    denied: ['Location is off or was not allowed. No problem: pick your district below.', 'لوکیشن بند ہے یا اجازت نہیں ملی۔ کوئی بات نہیں، نیچے اپنا ضلع چنیں۔', 'Location band hai ya ijazat nahi mili. Koi baat nahi, neeche apna zila chunein.'],
    nogeo: ['This browser cannot share location. Pick your district below.', 'یہ براؤزر لوکیشن نہیں دے سکتا۔ نیچے اپنا ضلع چنیں۔', 'Yeh browser location nahi de sakta. Neeche apna zila chunein.'],
    pick: ['Or choose district', 'یا ضلع چنیں', 'Ya zila chunein'],
    pickph: ['Select district…', 'ضلع چنیں…', 'Zila chunein…'],
    retry: ['Try location again', 'دوبارہ لوکیشن آزمائیں', 'Dobara location try karein'],
    fromgps: ['From your location', 'آپ کی لوکیشن سے', 'Aap ki location se'],
    fromcity: ['Near the centre of', 'اس ضلع کے مرکز کے قریب:', 'Is zile ke markaz ke qareeb:'],
    all: ['All', 'سب', 'Sab'],
    govt: ['Government', 'سرکاری', 'Sarkari'],
    charity: ['Charity', 'فلاحی', 'Charity'],
    big: ['Big hospitals', 'بڑے ہسپتال', 'Baray hospital'],
    km: ['km', 'کلومیٹر', 'km'],
    away: ['away (straight line)', 'دور (سیدھی لکیر میں)', 'door (seedhi lakeer mein)'],
    dir: ['Directions', 'راستہ دیکھیں', 'Rasta dekhein'],
    call: ['Call', 'کال کریں', 'Call karein'],
    guide: ['Details', 'تفصیل', 'Tafseel'],
    more: ['Show 10 more', 'مزید 10 دکھائیں', '10 aur dikhayein'],
    none: ['No hospital of this kind in our list near here.', 'اس قسم کا کوئی ہسپتال ہماری فہرست میں یہاں قریب نہیں۔', 'Is qisam ka koi hospital hamari list mein yahan qareeb nahi.'],
    far: ['The nearest hospital in our list is far. Our list may miss small hospitals near you; call 1122 in an emergency.', 'ہماری فہرست میں قریب ترین ہسپتال کافی دور ہے۔ ہو سکتا ہے آپ کے قریب کوئی چھوٹا ہسپتال فہرست میں نہ ہو۔ ایمرجنسی میں 1122 پر کال کریں۔', 'Hamari list mein sab se qareeb hospital kaafi door hai. Ho sakta hai aap ke qareeb koi chhota hospital list mein na ho. Emergency mein 1122 par call karein.'],
    note: ['Distance is a straight line; by road it is more. Call before you go. Emergency: 1122.', 'فاصلہ سیدھی لکیر میں ہے، سڑک سے زیادہ ہوگا۔ جانے سے پہلے فون کر لیں۔ ایمرجنسی: 1122۔', 'Faasla seedhi lakeer mein hai, sarak se zyada hoga. Jane se pehle phone kar lein. Emergency: 1122.'],
    err: ['Could not load the hospital list. Check your internet and try again.', 'ہسپتالوں کی فہرست نہیں کھلی۔ انٹرنیٹ چیک کر کے دوبارہ کوشش کریں۔', 'Hospitalon ki list nahi khuli. Internet check kar ke dobara koshish karein.'],
    few: ['Only these hospitals within 150 km have a checked location in our list. Smaller hospitals near you may be missing.', 'ہماری فہرست میں 150 کلومیٹر کے اندر صرف یہی ہسپتال ہیں جن کی جگہ ہم نے چیک کی ہے۔ آپ کے قریب چھوٹے ہسپتال اس میں شامل نہیں ہو سکتے۔', 'Hamari list mein 150 km ke andar sirf yehi hospital hain jin ki jagah hum ne check ki hai. Aap ke qareeb chhotay hospital is mein shamil nahi ho saktay.'],
    fulllist: ['See the full hospital list', 'پوری ہسپتال فہرست دیکھیں', 'Poori hospital list dekhein'],
    close: ['Close', 'بند کریں', 'Band karein']
  };
  var TY = {
    X: ['Teaching / specialist', 'ٹیچنگ / خصوصی ہسپتال', 'Teaching / khasoosi'],
    W: ['Charity / trust', 'فلاحی / ٹرسٹ', 'Charity / trust'],
    D: ['DHQ district hospital', 'ڈی ایچ کیو ضلعی ہسپتال', 'DHQ zila hospital'],
    T: ['THQ tehsil hospital', 'ٹی ایچ کیو تحصیل ہسپتال', 'THQ tehsil hospital'],
    C: ['Small govt hospital', 'چھوٹا سرکاری ہسپتال', 'Chhota sarkari hospital'],
    R: ['Rural Health Centre', 'رورل ہیلتھ سینٹر', 'Rural Health Centre'],
    M: ['Maryam Nawaz Hospital (small)', 'مریم نواز ہسپتال (چھوٹا)', 'Maryam Nawaz Hospital (chhota)']
  };

  function li() { var l = document.documentElement.lang; return l === 'ur' ? 1 : l === 'ur-Latn' ? 2 : 0; }
  function t(k) { return TX[k][li()]; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function km(a, b, c, d) {
    var r = Math.PI / 180, x = Math.pow(Math.sin((c - a) * r / 2), 2) + Math.cos(a * r) * Math.cos(c * r) * Math.pow(Math.sin((d - b) * r / 2), 2);
    return 12742 * Math.asin(Math.sqrt(x));
  }

  function css() {
    if (document.getElementById('nm-css')) return;
    var s = document.createElement('style'); s.id = 'nm-css';
    s.textContent =
      '.nm-btn{display:inline-flex;align-items:center;gap:8px;background:#d6a630;color:#17251e;border:0;border-radius:999px;padding:12px 20px;font:inherit;font-weight:800;font-size:1.02rem;cursor:pointer;box-shadow:0 4px 14px rgba(0,0,0,.18);min-height:46px}' +
      '.nm-btn:hover{background:#e7b84a}.nm-btn svg{flex:none}' +
      '.nm-ov{position:fixed;inset:0;background:rgba(10,30,20,.55);z-index:9999;display:flex;align-items:flex-end;justify-content:center}' +
      '@media(min-width:720px){.nm-ov{align-items:center}}' +
      '.nm-box{background:#fff;color:#17251e;width:100%;max-width:640px;max-height:92vh;overflow:auto;border-radius:18px 18px 0 0;padding:16px 16px 22px;box-shadow:0 -6px 30px rgba(0,0,0,.25)}' +
      '@media(min-width:720px){.nm-box{border-radius:18px}}' +
      '.nm-hd{display:flex;align-items:center;justify-content:space-between;gap:10px;position:sticky;top:-16px;background:#fff;padding:6px 0 8px;z-index:1}' +
      '.nm-hd h2{margin:0;font-size:1.2rem;color:#0f4a31}' +
      '.nm-x{border:0;background:#eef3f0;border-radius:50%;width:38px;height:38px;font-size:20px;cursor:pointer;color:#17251e;flex:none}' +
      '.nm-msg{background:#f3f7f4;border-radius:12px;padding:10px 12px;margin:8px 0;font-size:.95rem}' +
      '.nm-msg.warn{background:#fff6e0}' +
      '.nm-priv{font-size:.82rem;color:#4b5d54;margin:6px 0}' +
      '.nm-sel{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin:8px 0}.nm-sel select{flex:1;min-width:180px;padding:10px;border:1px solid #cfdcd4;border-radius:10px;font:inherit;background:#fff}' +
      '.nm-chips{display:flex;gap:6px;flex-wrap:wrap;margin:10px 0}' +
      '.nm-chips button{border:1px solid #cfdcd4;background:#fff;border-radius:999px;padding:7px 13px;font:inherit;font-size:.9rem;cursor:pointer;color:#17251e}' +
      '.nm-chips button[aria-pressed=true]{background:#145a3c;border-color:#145a3c;color:#fff}' +
      '.nm-list{list-style:none;margin:0;padding:0}' +
      '.nm-it{border:1px solid #e1e9e4;border-radius:14px;padding:12px;margin:8px 0}' +
      '.nm-top{display:flex;justify-content:space-between;gap:10px;align-items:flex-start}' +
      '.nm-n{font-weight:800;line-height:1.35}.nm-km{flex:none;background:#e8f3ed;color:#0f4a31;border-radius:10px;padding:4px 8px;font-weight:800;font-size:.9rem;white-space:nowrap}' +
      '.nm-meta{font-size:.85rem;color:#4b5d54;margin:3px 0 8px}' +
      '.nm-acts{display:flex;gap:6px;flex-wrap:wrap}.nm-acts a{display:inline-flex;align-items:center;gap:5px;text-decoration:none;border-radius:10px;padding:8px 12px;font-weight:700;font-size:.9rem;min-height:38px}' +
      '.nm-go{background:#145a3c;color:#fff}.nm-call{background:#fff;color:#145a3c;border:1px solid #145a3c}.nm-g{background:#f3f7f4;color:#17251e}' +
      '.nm-more{display:block;width:100%;margin:10px 0 0;padding:11px;border:1px dashed #145a3c;background:#fff;color:#145a3c;border-radius:12px;font:inherit;font-weight:700;cursor:pointer}' +
      '.nm-note{font-size:.8rem;color:#4b5d54;margin-top:10px}' +
      '.nm-retry{border:0;background:#145a3c;color:#fff;border-radius:10px;padding:9px 12px;font:inherit;font-weight:700;cursor:pointer}' +
      '.nm-spin{display:inline-block;width:14px;height:14px;border:2px solid #145a3c;border-right-color:transparent;border-radius:50%;animation:nmr .8s linear infinite;vertical-align:-2px;margin-inline-end:6px}@keyframes nmr{to{transform:rotate(360deg)}}';
    document.head.appendChild(s);
  }
  var PIN = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>';

  function loadData() {
    if (data) return Promise.resolve(data);
    return fetch(JSON_URL).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (j) { data = j; return j; });
  }

  function open(btn) {
    css(); lastBtn = btn || null;
    if (!box) {
      box = document.createElement('div'); box.className = 'nm-ov'; box.setAttribute('role', 'dialog'); box.setAttribute('aria-modal', 'true');
      box.addEventListener('click', function (e) { if (e.target === box) close(); });
      document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && box && box.parentNode) close(); });
    }
    box.dir = li() === 1 ? 'rtl' : 'ltr';
    box.innerHTML = '<div class="nm-box"><div class="nm-hd"><h2 id="nm-h">' + t('title') + '</h2><button class="nm-x" aria-label="' + t('close') + '">×</button></div>' +
      '<div id="nm-st" class="nm-msg"><span class="nm-spin"></span>' + t('asking') + '</div><p class="nm-priv">' + t('privacy') + '</p><div id="nm-body"></div></div>';
    box.setAttribute('aria-labelledby', 'nm-h');
    box.querySelector('.nm-x').onclick = close;
    document.body.appendChild(box); document.body.style.overflow = 'hidden';
    box.querySelector('.nm-x').focus();
    var dp = loadData();
    if (!navigator.geolocation) { dp.then(function () { fallback('nogeo'); }, fail); return; }
    navigator.geolocation.getCurrentPosition(function (p) {
      here = [p.coords.latitude, p.coords.longitude]; place = '';
      status(t('loading'), true);
      dp.then(function () { shown = 10; render(); }, fail);
    }, function () { dp.then(function () { fallback('denied'); }, fail); },
    { enableHighAccuracy: false, timeout: 15000, maximumAge: 300000 });
  }
  function close() { if (box && box.parentNode) box.parentNode.removeChild(box); document.body.style.overflow = ''; if (lastBtn) lastBtn.focus(); }
  function status(msg, spin, warn) { var s = box.querySelector('#nm-st'); s.className = 'nm-msg' + (warn ? ' warn' : ''); s.innerHTML = (spin ? '<span class="nm-spin"></span>' : '') + msg; }
  function fail() { status(t('err'), false, true); }

  function districts() {
    var m = {};
    data.forEach(function (h) { var k = h.d; (m[k] = m[k] || []).push(h); });
    return m;
  }
  function centre(list) {
    // middle of the district's bigger hospitals (DHQ / teaching first), else all of them
    var big = list.filter(function (h) { return h.t === 'D' || h.t === 'X'; }), L = big.length ? big : list, a = 0, b = 0;
    L.forEach(function (h) { a += h.la; b += h.lo; });
    return [a / L.length, b / L.length];
  }
  function picker(withRetry) {
    var dm = districts(), names = Object.keys(dm).sort();
    var h = '<div class="nm-sel"><label for="nm-d">' + t('pick') + '</label><select id="nm-d"><option value="">' + t('pickph') + '</option>' +
      names.map(function (n) { return '<option value="' + esc(n) + '"' + (n === place ? ' selected' : '') + '>' + esc(n) + (dm[n][0].du ? ' / ' + esc(dm[n][0].du) : '') + '</option>'; }).join('') + '</select>' +
      (withRetry ? '<button class="nm-retry" id="nm-r">' + t('retry') + '</button>' : '') + '</div>';
    return h;
  }
  function wirePicker() {
    var sel = box.querySelector('#nm-d');
    if (sel) sel.onchange = function () { if (!sel.value) return; place = sel.value; here = centre(districts()[place]); shown = 10; render(); };
    var r = box.querySelector('#nm-r'); if (r) r.onclick = function () { open(lastBtn); };
  }
  function fallback(why) {
    status(t(why), false, true);
    box.querySelector('#nm-body').innerHTML = picker(why === 'denied');
    wirePicker();
  }

  function keep(h) {
    if (filt === 'govt') return h.t !== 'W';
    if (filt === 'charity') return h.t === 'W';
    if (filt === 'big') return h.t === 'X' || h.t === 'D';
    return true;
  }
  function render() {
    var L = li();
    status(place ? t('fromcity') + ' ' + esc(place) : t('fromgps'), false);
    var all = data.map(function (h) { return { h: h, k: km(here[0], here[1], h.la, h.lo) }; }).sort(function (a, b) { return a.k - b.k; });
    var list = all.filter(function (x) { return keep(x.h); }), cut = 0;
    if (list.length && list[0].k <= 150) { var n0 = list.length; list = list.filter(function (x) { return x.k <= 150; }); cut = n0 - list.length; }
    var chips = ['all', 'govt', 'charity', 'big'].map(function (f) { return '<button data-f="' + f + '" aria-pressed="' + (f === filt) + '">' + t(f) + '</button>'; }).join('');
    var html = '<div class="nm-chips" role="group">' + chips + '</div>';
    if (list.length && list[0].k > 40) html += '<div class="nm-msg warn">' + t('far') + '</div>';
    if (!list.length) html += '<div class="nm-msg">' + t('none') + '</div>';
    html += '<ol class="nm-list">' + list.slice(0, shown).map(function (x) {
      var h = x.h, nm = L === 1 && h.u ? h.u : h.n, d = x.k < 10 ? x.k.toFixed(1) : Math.round(x.k);
      var dir = 'https://www.google.com/maps/dir/?api=1&destination=' + h.la + ',' + h.lo;
      var tel = h.ph ? h.ph.replace(/[^\d+]/g, '') : '';
      return '<li class="nm-it"><div class="nm-top"><div class="nm-n">' + esc(nm) + '</div><span class="nm-km">' + d + ' ' + t('km') + '</span></div>' +
        '<div class="nm-meta">' + esc((TY[h.t] || ['', '', ''])[L]) + ' · ' + esc(L === 1 && h.du ? h.du : h.d) + (h.ph ? ' · <span dir="ltr">' + esc(h.ph) + '</span>' : '') + '</div>' +
        '<div class="nm-acts"><a class="nm-go" href="' + dir + '" target="_blank" rel="noopener">' + PIN + t('dir') + '</a>' +
        (tel.length >= 6 ? '<a class="nm-call" href="tel:' + tel + '">' + t('call') + '</a>' : '') +
        (h.g ? '<a class="nm-g" href="' + GUIDE_BASE + h.g + '.html">' + t('guide') + '</a>' : '') + '</div></li>';
    }).join('') + '</ol>';
    if (list.length > shown) html += '<button class="nm-more" id="nm-m">' + t('more') + '</button>';
    else if (cut && list.length < 10) html += '<div class="nm-msg warn">' + t('few') + ' <a href="' + GUIDE_BASE + 'government-hospital.html">' + t('fulllist') + '</a></div>';
    html += picker(false) + '<p class="nm-note">' + t('note') + '</p>';
    var body = box.querySelector('#nm-body'); body.innerHTML = html;
    [].forEach.call(body.querySelectorAll('.nm-chips button'), function (b) { b.onclick = function () { filt = b.getAttribute('data-f'); shown = 10; render(); }; });
    var m = body.querySelector('#nm-m'); if (m) m.onclick = function () { shown += 10; render(); };
    wirePicker();
  }

  function label() {
    [].forEach.call(document.querySelectorAll('[data-nearme] .nm-l'), function (s) { s.textContent = t('btn'); });
  }
  function init() {
    css();
    [].forEach.call(document.querySelectorAll('[data-nearme]'), function (b) {
      if (!b.querySelector('.nm-l')) b.innerHTML = PIN + '<span class="nm-l"></span>';
      b.classList.add('nm-btn'); b.onclick = function (e) { e.preventDefault(); open(b); };
    });
    label();
    new MutationObserver(label).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
  }
  window.MuftNearMe = { open: open };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
