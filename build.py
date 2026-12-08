# Saliek index.html no Apps Script Index.html (lietotne) + ātrā savienojuma (Cloudflare) + sākuma ekrāna piedāvājuma.
# Palaid: python3 build.py   © VAITKEVIX
import re
app = open('apps-script/Index.html', encoding='utf-8').read()
old = open('apps-script/wrapper-old.html', encoding='utf-8').read()
API = 'https://vaitkevix.cloud/sh/api/izv'

head = '''
  <title>SH | Izvešanas pieteikumi</title>
  <meta name="theme-color" content="#0f6b5c">
  <meta name="apple-mobile-web-app-capable" content="yes">
  <meta name="mobile-web-app-capable" content="yes">
  <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
  <meta name="apple-mobile-web-app-title" content="Izvešana">
  <meta name="author" content="VAITKEVIX">
  <link rel="icon" type="image/svg+xml" href="favicon.svg">
  <link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png">
  <link rel="apple-touch-icon" href="icon.png">
  <link rel="manifest" href="manifest.json">
  <link rel="preconnect" href="https://vaitkevix.cloud/sh/api">
  <script>
  /* Ātrā versija: google.script.run → Cloudflare (dati Cloudflare D1, bez Google). © VAITKEVIX */
  (function () {
    var API = '%s';
    function call(fn, args, ok, fail, uo) {
      var t = ''; try { t = localStorage.getItem('sh_t') || ''; } catch (e) {}   // portāla sesija — mainīt var tikai ielogojies
      fetch(API + '?fn=' + encodeURIComponent(fn) + (t ? '&t=' + encodeURIComponent(t) : ''), { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(args) })
        .then(function (r) { return r.json(); })
        .then(function (j) { if (j.notices) notices(j.notices); if (!j.ok) throw new Error(j.error || 'Kļūda'); if (ok) ok(j.result, uo); })
        .catch(function (e) { if (fail) fail(e, uo); else console.error(e); });
    }
    // Ja Google noraidīja fonā saglabātu darbību — parāda vienreiz
    function notices(list) {
      var seen = {}; try { seen = JSON.parse(localStorage.getItem('izv_seen') || '{}'); } catch (e) {}
      list.forEach(function (n) { if (seen[n.id]) return; seen[n.id] = 1; setTimeout(function () { if (window.toast) toast(n.text, 'err'); else alert(n.text); }, 800); });
      try { localStorage.setItem('izv_seen', JSON.stringify(seen)); } catch (e) {}
    }
    function runner(ok, fail, uo) {
      return new Proxy({}, { get: function (_, name) {
        if (name === 'withSuccessHandler') return function (h) { return runner(h, fail, uo); };
        if (name === 'withFailureHandler') return function (h) { return runner(ok, h, uo); };
        if (name === 'withUserObject') return function (o) { return runner(ok, fail, o); };
        if (typeof name !== 'string' || name === 'then') return undefined;
        return function () { call(name, Array.prototype.slice.call(arguments), ok, fail, uo); };
      } });
    }
    var q = {}; new URLSearchParams(location.search).forEach(function (v, k) { q[k] = v; });
    window.google = window.google || {};
    google.script = { run: runner(), url: { getLocation: function (cb) { cb({ parameter: q, parameters: {}, hash: location.hash.slice(1) }); } }, host: { close: function () {}, setHeight: function () {} } };
  })();
  </script>''' % API

app = app.replace("'https:\\/\\/drive.google.com/thumbnail?id='", "'https://vaitkevix.cloud/sh/api/img?id='")
app = re.sub(r'\s*<title>[^<]*</title>', '', app, count=1)
app = app.replace('<meta charset="utf-8">', '<meta charset="utf-8">' + head, 1)

# sākuma ekrāna piedāvājums no vecās ietvara lapas (bez iframe)
style = re.search(r'<style>([\s\S]*?)</style>', old).group(1)
style = style[style.index('/* ===== Pievienot'):]
# tumšais izskats pēc SH tēmas (data-theme), nevis pēc ierīces iestatījuma
def _dark(m):
    out = []
    for r in m.group(1).split('}'):
        if not r.strip(): continue
        sel, dec = r.split('{', 1)
        out.append(','.join(':root[data-theme="dark"] ' + x.strip() for x in sel.split(',')) + '{' + dec + '}')
    return ' '.join(out)
style = re.sub(r'@media \(prefers-color-scheme: dark\)\{(.*?\})\s*\}', _dark, style, flags=re.S)
script = re.search(r'<script>([\s\S]*?)</script>', old).group(1)
script = script[script.index('// ===== Pievienot'):]
# valodas (LV paliek kā bija): teksti caur L3 (window.SHI no sh-i18n.js)
for _a, _b in [
    ('tellApp("Lietotne pievienota sākuma ekrānam")', 'tellApp(L3("Lietotne pievienota sākuma ekrānam", "Приложение добавлено на главный экран", "The app was added to the home screen"))'),
    ('tellApp("Lietotne jau ir sākuma ekrānā")', 'tellApp(L3("Lietotne jau ir sākuma ekrānā", "Приложение уже на главном экране", "The app is already on the home screen"))'),
    ("data-a=\"later\">Vēlāk</button><button class=\"btn-p\" data-a=\"add\">Pievienot</button>", "data-a=\"later\">' + L3('Vēlāk', 'Позже', 'Later') + '</button><button class=\"btn-p\" data-a=\"add\">' + L3('Pievienot', 'Добавить', 'Add') + '</button>"),
    ("body = '<ol><li>Apakšā (vai augšā) spiediet ' + share + ' <b>Kopīgot</b></li><li>Izvēlieties ' + plus + ' <b>Pievienot sākuma ekrānam</b></li><li>Spiediet <b>Pievienot</b></li></ol><div class=\"row\"><button class=\"btn-g\" data-a=\"later\">Sapratu</button></div>';",
     "body = L3('<ol><li>Apakšā (vai augšā) spiediet ' + share + ' <b>Kopīgot</b></li><li>Izvēlieties ' + plus + ' <b>Pievienot sākuma ekrānam</b></li><li>Spiediet <b>Pievienot</b></li></ol>', '<ol><li>Внизу (или вверху) нажмите ' + share + ' <b>Поделиться</b></li><li>Выберите ' + plus + ' <b>На экран «Домой»</b></li><li>Нажмите <b>Добавить</b></li></ol>', '<ol><li>At the bottom (or top) tap ' + share + ' <b>Share</b></li><li>Choose ' + plus + ' <b>Add to Home Screen</b></li><li>Tap <b>Add</b></li></ol>') + '<div class=\"row\"><button class=\"btn-g\" data-a=\"later\">' + L3('Sapratu', 'Понятно', 'Got it') + '</button></div>';"),
    ("body = '<ol><li>Pārlūkā spiediet izvēlni ' + dots + '</li><li>Izvēlieties <b>Pievienot sākuma ekrānam</b> vai <b>Instalēt lietotni</b></li></ol><div class=\"row\"><button class=\"btn-g\" data-a=\"later\">Sapratu</button></div>';",
     "body = L3('<ol><li>Pārlūkā spiediet izvēlni ' + dots + '</li><li>Izvēlieties <b>Pievienot sākuma ekrānam</b> vai <b>Instalēt lietotni</b></li></ol>', '<ol><li>В браузере нажмите меню ' + dots + '</li><li>Выберите <b>Добавить на главный экран</b> или <b>Установить приложение</b></li></ol>', '<ol><li>In the browser tap the menu ' + dots + '</li><li>Choose <b>Add to Home screen</b> or <b>Install app</b></li></ol>') + '<div class=\"row\"><button class=\"btn-g\" data-a=\"later\">' + L3('Sapratu', 'Понятно', 'Got it') + '</button></div>';"),
    ("<div><b>Ielieciet lietotni sākuma ekrānā</b><small>Atvērsiet ar vienu pieskārienu, kā parastu lietotni</small></div><button class=\"x\" data-a=\"later\" aria-label=\"Aizvērt\">×</button>",
     "<div><b>' + L3('Ielieciet lietotni sākuma ekrānā', 'Добавьте приложение на главный экран', 'Put the app on your home screen') + '</b><small>' + L3('Atvērsiet ar vienu pieskārienu, kā parastu lietotni', 'Откроете одним касанием, как обычное приложение', 'Open it with one tap, like a normal app') + '</small></div><button class=\"x\" data-a=\"later\" aria-label=\"' + L3('Aizvērt', 'Закрыть', 'Close') + '\">×</button>"),
]:
    assert script.count(_a) == 1, _a[:60]
    script = script.replace(_a, _b)
app = app.replace('</body>', '<style>' + style + '</style>\n<script>' + script + '</script>\n</body>', 1)
open('index.html', 'w', encoding='utf-8').write(app)
print('index.html', len(app))

# ===== Kopējās funkcijas (kā Aizvietošanā): ieeja ar PIN, izvēlne, pamācība soli pa solim =====
import hashlib
addon = open('sh-addon.js', encoding='utf-8').read()
ver = hashlib.sha1(addon.encode()).hexdigest()[:8]
shx = '''<style>@media(max-width:420px){.t-long{display:none}}@media(min-width:421px){.t-short{display:none}}</style><style>#lockCard #carrierUser,#lockCard #siaDl{display:none}</style>
<script>
window.SHX = {
  app: 'izv', title: ['Jauns pieteikums', 'Новая заявка', 'New request'], api: 'https://vaitkevix.cloud/sh/api',
  sub: ['Lai pieteiktu, ievadiet savu PIN kodu', 'Чтобы подать заявку, введите свой PIN', 'Enter your PIN to make a request'], hint: ['Tas pats PIN, kas Aizvietošanā.', 'Тот же PIN, что в «Замещении».', 'The same PIN as in Substitution.'],
  gateIn: '#new-task',
  homeTab: function (k) { return k === 'izvedejs' ? 'carrier' : 'new-task'; },
  tourKind: function (u) { return state.tab === 'carrier' && state.unlocked ? 'izvedejs' : (u && u.kind === 'admin' ? 'admin' : 'pieteicejs'); },
  loggedIn: function () { return !!state.pin; },
  switchTab: function (t) { switchTab(t); },
  closeMenu: function () { closeHelp(); },
  a2hs: function () { a2hsAsk(); },
  onUser: function (u) { shxReq(u); },
  onOut: function () { if (state.pin) try { lockCarrier(); } catch (e) {} },
  tours: {
    pieteicejs: [
      { title: ['Sveiki!', 'Здравствуйте!', 'Hello!'], text: ['Īsa pamācība, kā pieteikt izvešanu. Aizņems pusminūti.', 'Короткая инструкция, как заказать вывоз. Займёт полминуты.', 'A short guide on how to request a collection. Takes half a minute.'] },
      { sel: '#tabs', title: ['Cilnes', 'Вкладки', 'Tabs'], text: ['Jauns — pieteikt izvešanu. Saraksts — visi pieteikumi un to statuss. Izvedējs — izvedējiem. Statistika — kopsavilkums.', 'Новая — заказать вывоз. Заявки — все заявки и их статус. Вывозчик — для вывозчиков. Статистика — сводка.', 'New — request a collection. Requests — all requests and their status. Carrier — for carriers. Statistics — summary.'] },
      { sel: '#aiMsgBtn', tab: 'new-task', title: ['Pieteikt ar AI', 'Заявка с AI', 'Request with AI'], text: ['Ielīmējiet vai nodiktējiet ziņu — forma aizpildīsies pati.', 'Вставьте или надиктуйте сообщение — форма заполнится сама.', 'Paste or dictate a message — the form fills itself.'] },
      { sel: '#dz-new', tab: 'new-task', title: ['Bilde pirms', 'Фото до', 'Photo before'], text: ['Nofotografējiet, kas jāizved. Bilde ir obligāta, datums un adrese uzliksies pati.', 'Сфотографируйте, что нужно вывезти. Фото обязательно, дата и адрес поставятся сами.', 'Photograph what needs collecting. The photo is required; date and address are added automatically.'] },
      { sel: '#addrCombo', tab: 'new-task', title: ['Adrese', 'Адрес', 'Address'], text: ['Sāciet rakstīt adresi vai izvēlieties tuvāko. Nesen lietotās ir zem lauka.', 'Начните вводить адрес или выберите ближайший. Недавние — под полем.', 'Start typing the address or pick the nearest. Recent ones are under the field.'] },
      { sel: '#requester', tab: 'new-task', title: ['Pasūtītājs', 'Заказчик', 'Requester'], text: ['Jūsu vārds ir aizpildīts automātiski.', 'Ваше имя заполнено автоматически.', 'Your name is filled in automatically.'] },
      { sel: '#kindSeg', tab: 'new-task', title: ['Ko izvest', 'Что вывезти', 'What to collect'], text: ['Lapas, zari vai bio. Lapām norādiet aptuveno maisu skaitu.', 'Листья, ветки или био. Для листьев укажите примерное число мешков.', 'Leaves, branches or bio. For leaves give the approximate number of bags.'] },
      { sel: 'label:has(#urgent), #urgent', tab: 'new-task', title: ['Steidzami', 'Срочно', 'Urgent'], text: ['Ieslēdziet, ja vajag ātri — izvedējs to redzēs saraksta augšā.', 'Включите, если нужно быстро — вывозчик увидит заявку вверху списка.', 'Turn on if it is urgent — the carrier will see it at the top of the list.'] },
      { sel: '#submitBtn', tab: 'new-task', title: ['Nosūtīt', 'Отправить', 'Send'], text: ['Pieteikums saglabājas uzreiz, arī ar vāju internetu.', 'Заявка сохраняется сразу, даже при слабом интернете.', 'The request is saved at once, even with weak internet.'] },
      { sel: '#searchInput', tab: 'task-list', title: ['Saraksts', 'Список', 'List'], text: ['Meklējiet pēc adreses, pasūtītāja vai ID un sekojiet statusam.', 'Ищите по адресу, заказчику или ID и следите за статусом.', 'Search by address, requester or ID and follow the status.'] },
      { sel: '.help-btn', tab: 'new-task', title: ['Izvēlne', 'Меню', 'Menu'], text: ['Šeit ir pamācība, pievienošana sākuma ekrānam un iziešana.', 'Здесь инструкция, добавление на главный экран и выход.', 'Here is the guide, adding to the home screen and signing out.'] },
      { title: ['Viss gatavs!', 'Всё готово!', 'All set!'], text: ['Veiksmīgu darbu!', 'Удачной работы!', 'Have a good day at work!'] }
    ],
    izvedejs: [
      { title: ['Sveiki!', 'Здравствуйте!', 'Hello!'], text: ['Īsa pamācība izvedējam. Aizņems pusminūti.', 'Короткая инструкция для вывозчика. Займёт полминуты.', 'A short guide for carriers. Takes half a minute.'] },
      { sel: '#carrierContainer', tab: 'carrier', title: ['Jūsu darbi', 'Ваши работы', 'Your jobs'], text: ['Šeit ir visi neizpildītie pieteikumi. Steidzamie — augšā.', 'Здесь все невыполненные заявки. Срочные — вверху.', 'Here are all open requests. Urgent ones are at the top.'] },
      { sel: '#carrierContainer .card, #carrierContainer', tab: 'carrier', title: ['Atzīmēt izpildītu', 'Отметить выполненным', 'Mark as done'], text: ['Atveriet pieteikumu, pievienojiet bildi pēc un norādiet apjomu, tad spiediet Izpildīts.', 'Откройте заявку, добавьте фото после и укажите объём, затем подтвердите выполнение.', 'Open a request, add a photo after and the amount, then confirm completion.'] },
      { sel: '#carrierWho', tab: 'carrier', title: ['Jūsu uzņēmums', 'Ваша компания', 'Your company'], text: ['Šeit redzams, ar kuru SIA esat pieslēdzies. Iziet — tepat.', 'Здесь видно, под какой SIA вы вошли. Выход — здесь же.', 'Shows which SIA you are signed in as. Sign out is right here.'] },
      { sel: '.help-btn', tab: 'carrier', title: ['Izvēlne', 'Меню', 'Menu'], text: ['Pamācība, pievienošana sākuma ekrānam un iziešana.', 'Инструкция, добавление на главный экран и выход.', 'Guide, adding to the home screen and signing out.'] },
      { title: ['Viss gatavs!', 'Всё готово!', 'All set!'], text: ['Veiksmīgu darbu!', 'Удачной работы!', 'Have a good day at work!'] }
    ]
  }
};
window.SHX.tours.admin = window.SHX.tours.pieteicejs;
function shxReq(u) {
  var sel = document.getElementById('requester'); if (!sel || !u) return;
  var n = String(u.name || '').toLowerCase(), opts = [].slice.call(sel.options);
  var o = opts.find(function (x) { return x.value.toLowerCase() === n; }) || opts.find(function (x) { return x.value && x.value.toLowerCase().indexOf(n) === 0; });
  if (!o && sel.options.length > 1) { o = new Option(u.name, u.name); sel.add(o); }
  if (o) sel.value = o.value;
  sel.disabled = u.kind !== 'admin' && !!o;
}
/* Izvedējs: tikai SIA parole (uzņēmumu nosaka pēc paroles) */
window.checkCarrierPin = function () {
  var inp = document.getElementById('carrierPinInput'), btn = document.getElementById('pinBtn');
  var pw = inp.value.trim(); if (!pw) return inp.focus();
  setBusy(btn, true, L3('Pārbauda…', 'Проверка…', 'Checking…'));
  SHXR.who(pw).then(function (u) {
    if (u.kind !== 'izvedejs' || !u.carrierPin) throw new Error(L3('Ievadiet sava uzņēmuma (SIA) paroli', 'Введите пароль своей компании (SIA)', 'Enter your company (SIA) password'));
    state.unlocked = true; state.pin = u.carrierPin; state.access = null;
    var rem = document.getElementById('pinRemember');
    try { (rem && rem.checked ? localStorage : sessionStorage).setItem('carrierPin', u.carrierPin); localStorage.setItem('carrierUser', u.name); } catch (e) {}
    renderCarrierList(); SHXR.maybeTourKind('izvedejs');
  }).catch(function (err) {
    setBusy(btn, false, L3('Pieslēgties', 'Войти', 'Sign in'));
    var card = document.getElementById('lockCard'); if (card) { card.classList.remove('shake'); void card.offsetWidth; card.classList.add('shake'); }
    inp.value = ''; toast(/fetch|network/i.test(err.message) ? L3('Nav interneta', 'Нет интернета', 'No internet') : (err.message === 'Nepareizs PIN' || err.message === 'Nepareiza parole' ? L3('Nepareiza parole', 'Неверный пароль', 'Wrong password') : err.message), 'err');
  });
};
(function () {
  if (location.hash === '#carrier') { var st = document.createElement('style'); st.textContent = '#tabs .tab[data-tab="new-task"],#tabs .tab[data-tab="analytics"]{display:none!important}'; document.head.appendChild(st);
    setTimeout(function () { switchTab('carrier'); if (typeof moveTabInd === 'function') moveTabInd(); }, 60); }
  var sd = window.setupDropdowns; if (sd) window.setupDropdowns = function () { var r = sd.apply(this, arguments); shxReq(SHXR.user()); return r; };
  var f = document.getElementById('taskForm'); if (f) f.addEventListener('reset', function () { setTimeout(function () { shxReq(SHXR.user()); }, 0); });
  var oh = window.openHelp; if (oh) window.openHelp = function () { oh.apply(this, arguments); SHXR.showMenu(document.querySelector('#help .help-body')); };
})();
</script>
<script src="sh-addon.js?v=%s"></script>
''' % ver
app = open('index.html', encoding='utf-8').read().replace('</body>', shx + '</body>', 1)
open('index.html', 'w', encoding='utf-8').write(app)
print('SHX', ver)

# SH tēma: tikai data-sh / data-theme (gaišs/tumšs no portāla). Izskats = sh-ui.css (Portāls v2) + <style id="v2"> Index.html beigās; vecā sh-theme.css vairs netiek ielādēta
import re as _re
_s = open('index.html', encoding='utf-8').read()
_s = _re.sub(r'\n?<!--SH-THEME-->.*?<!--/SH-THEME-->', '', _s, flags=_re.S)
_s = _s.replace('</head>', '\n<!--SH-THEME--><script>/*SH tēma: kopīga ar portālu (sh_theme), mainās uzreiz*/(function(d){d.setAttribute("data-sh","izv");function a(t){d.setAttribute("data-theme",t==="dark"?"dark":"light")}try{a(localStorage.getItem("sh_theme"))}catch(e){}addEventListener("storage",function(e){if(e.key==="sh_theme")a(e.newValue)});addEventListener("message",function(e){var m=e.data;if(e.origin===location.origin&&m&&m.sh==="theme")a(m.t)})})(document.documentElement)</script><!--/SH-THEME-->\n</head>', 1)
open('index.html', 'w', encoding='utf-8').write(_s)
