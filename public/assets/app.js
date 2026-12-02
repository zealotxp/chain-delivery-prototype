/* 连锁同城配送小程序原型 - 通用交互与组件渲染
   纯前端、零依赖，file:// 直接打开可运行 */
(function () {
  const P = 'M';
  const ICONS = {
    home: 'M3 10.6 12 3l9 7.6V20a1 1 0 0 1-1 1h-5v-7H9v7H4a1 1 0 0 1-1-1z',
    grid: 'M4 4h6v6H4zM14 4h6v6h-6zM4 14h6v6H4zM14 14h6v6h-6z',
    nearby: 'M12 21s7-6.1 7-11a7 7 0 1 0-14 0c0 4.9 7 11 7 11z M12 10.2v.01',
    life: 'M4 5a2 2 0 0 1 2-2h12v18H6a2 2 0 0 1-2-2z M4 19a2 2 0 0 1 2-2h12',
    mine: 'M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8z M4 21a8 8 0 0 1 16 0',
    search: 'M11 19a8 8 0 1 0 0-16 8 8 0 0 0 0 16z M21 21l-4.3-4.3',
    cart: 'M3 4h2l2.4 11.2a2 2 0 0 0 2 1.6h7.8a2 2 0 0 0 2-1.6L21 8H6 M9 21h.01 M17 21h.01',
    back: 'm15 5-7 7 7 7',
    right: 'm9 5 7 7-7 7',
    up: 'm6 14 6-6 6 6',
    down: 'm6 9 6 6 6-6',
    more: 'M5 12h.01 M12 12h.01 M19 12h.01',
    dot: 'M12 6v.01 M12 12v.01 M12 18v.01',
    target: 'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18z M12 16a4 4 0 1 0 0-8 4 4 0 0 0 0 8z',
    close: 'M6 6l12 12 M18 6 6 18',
    check: 'm5 13 4 4L19 7',
    plus: 'M12 5v14 M5 12h14',
    minus: 'M5 12h14',
    trash: 'M4 7h16 M9 7V4h6v3 M6 7l1 13h10l1-13 M10 11v6 M14 11v6',
    gift: 'M20 12v9H4v-9 M2 7h20v5H2z M12 22V7 M12 7H7.5a2.5 2.5 0 1 1 0-5C11 2 12 7 12 7z M12 7h4.5a2.5 2.5 0 1 0 0-5C13 2 12 7 12 7z',
    card: 'M2 7h20v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1z M2 10h20 M6 15h4',
    book: 'M4 4h7a3 3 0 0 1 3 3v13a3 3 0 0 0-3-3H4z M20 4h-3a3 3 0 0 0-3 3v13a3 3 0 0 1 3-3h3z',
    truck: 'M3 6h11v10H3z M14 9h4l3 3v4h-7z M7 19a2 2 0 1 0 0-4 2 2 0 0 0 0 4z M17 19a2 2 0 1 0 0-4 2 2 0 0 0 0 4z',
    store: 'M3 9h18l-1-5H4z M4 9v11h16V9 M9 20v-6h6v6',
    clock: 'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18z M12 7v5l3 2',
    star: 'm12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1-5.4-2.9-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z',
    edit: 'M4 20h4l10-10-4-4L4 16z M14 6l4 4',
    location: 'M12 21s7-6.1 7-11a7 7 0 1 0-14 0c0 4.9 7 11 7 11z M12 12a2 2 0 1 0 0-4 2 2 0 0 0 0 4z',
    warn: 'M12 3 2 21h20z M12 9v5 M12 17h.01',
    info: 'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18z M12 11v5 M12 8h.01',
    shield: 'M12 2 4 5v6c0 5 3.4 9.3 8 11 4.6-1.7 8-6 8-11V5z M9 12l2 2 4-4',
    money: 'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18z M8 9h8 M8 13h8 M12 8v9',
    users: 'M9 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8z M2 21a7 7 0 0 1 14 0 M17 5a4 4 0 0 1 0 8 M18 21a6 6 0 0 0-3-5.2',
    box: 'M3 7 12 3l9 4v10l-9 4-9-4z M3 7l9 4 9-4 M12 11v10',
    leaf: 'M20 4C9 4 4 9 4 16a4 4 0 0 0 4 4c7 0 12-5 12-16z M4 20c3-6 7-9 12-11',
    cake: 'M4 20h16v-6H4z M6 14V9a2 2 0 0 1 4 0v5 M14 14V9a2 2 0 0 1 4 0v5 M12 4v3',
    wine: 'M8 3h8l-1 6a3 3 0 0 1-6 0z M12 12v8 M8 20h8',
    send: 'M22 2 11 13 M22 2l-7 20-4-9-9-4z',
    qr: 'M4 4h6v6H4z M14 4h6v6h-6z M4 14h6v6H4z M14 14h2v2h-2z M18 14h2v2h-2z M14 18h2v2h-2z M18 18h2v2h-2z',
    scan: 'M4 8V4h4 M20 8V4h-4 M4 16v4h4 M20 16v4h-4 M3 12h18',
    service: 'M4 14v-2a8 8 0 0 1 16 0v2 M4 14h3v6H5a1 1 0 0 1-1-1z M20 14h-3v6h2a1 1 0 0 0 1-1z M20 20a4 4 0 0 1-4 4h-2',
    refresh: 'M20 11a8 8 0 1 0-2.3 6.3 M20 5v6h-6',
    note: 'M5 3h9l5 5v13H5z M14 3v5h5 M8 12h8 M8 16h6',
    tag: 'M3 12V4h8l10 10-8 8z M7.5 7.5h.01',
    sparkles: 'm12 3 1.5 4.5L18 9l-4.5 1.5L12 15l-1.5-4.5L6 9l4.5-1.5z M19 15l.7 2.3L22 18l-2.3.7L19 21l-.7-2.3L16 18l2.3-.7z',
    filter: 'M3 5h18 M6 12h12 M10 19h4',
    share: 'M12 16V3 M8 7l4-4 4 4 M5 13v7h14v-7',
    phone: 'M6 3h3l2 5-2 2a12 12 0 0 0 5 5l2-2 5 2v3a2 2 0 0 1-2 2A17 17 0 0 1 4 5a2 2 0 0 1 2-2z',
    heart: 'M12 20s-8-4.9-8-10a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 5.1-8 10-8 10z',
    package: 'M3 7 12 3l9 4v10l-9 4-9-4z M3 7l9 4 9-4 M12 11v10 M7 5l9 4',
    wallet: 'M3 7a2 2 0 0 1 2-2h13v4 M3 7v12a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-8H6a3 3 0 0 1-3-4z M17 13h.01',
    list: 'M8 6h13 M8 12h13 M8 18h13 M3 6h.01 M3 12h.01 M3 18h.01',
    camera: 'M3 7h4l2-3h6l2 3h4v13H3z M12 17a4 4 0 1 0 0-8 4 4 0 0 0 0 8z'
  };

  const mem = {};
  const Store = {
    get(k, def) {
      try { const v = localStorage.getItem('cdp_' + k); return v === null ? (k in mem ? mem[k] : def) : JSON.parse(v); }
      catch (e) { return k in mem ? mem[k] : def; }
    },
    set(k, v) { mem[k] = v; try { localStorage.setItem('cdp_' + k, JSON.stringify(v)); } catch (e) {} }
  };

  // 图标统一使用 PNG（public/icons），以 CSS mask 着色以继承 currentColor
  const PNG_ICONS = Object.keys(ICONS).concat(['megaphone', 'user']);
  function svg(name, size) {
    const n = PNG_ICONS.indexOf(name) >= 0 ? name : 'info';
    const s = size || 20;
    return '<span class="ico ico-' + n + '" aria-hidden="true" style="width:' + s + 'px;height:' + s + 'px;--ico:url(/icons/' + n + '.png)"></span>';
  }
  function phInner(key, el) {
    const p = DB.PH[key] || DB.PH.gift;
    const isHero = el ? el.classList.contains('hero') : false;
    const src = isHero ? '/images/hero-home.png' : '/images/ph-' + (DB.PH[key] ? key : 'gift') + '.png';
    return '<img class="ph-img" src="' + src + '" alt="' + p.label + '" loading="lazy" decoding="async"><span class="ph-label">' + p.label + '</span>';
  }

  const DB = window.DB;
  const byId = (arr, id) => arr.find(x => x.id === id) || arr[0];

  const App = {
    ICONS, Store, svg,
    q(k) { const m = new RegExp('[?&]' + k + '=([^&]*)').exec(location.search); return m ? decodeURIComponent(m[1]) : ''; },
    product(id) { return byId(DB.PRODUCTS, id); },
    store(id) { return byId(DB.STORES, id); },
    article(id) { return byId(DB.ARTICLES, id); },
    phHtml(key, cls) {
      const p = DB.PH[key] || DB.PH.gift;
      return '<div class="ph ' + (cls || 'square') + '" data-ph="' + key + '" data-mounted="1" style="background:' + p.bg + '">' +
        phInner(key) + '</div>';
    },
    mountIcons(root) {
      (root || document).querySelectorAll('[data-icon]').forEach(el => {
        if (el.dataset.mounted) return;
        el.innerHTML = svg(el.dataset.icon, Number(el.dataset.size) || 20);
        el.dataset.mounted = '1';
        el.style.display = 'inline-flex';
        el.style.alignItems = 'center';
      });
    },
    mountPh(root) {
      (root || document).querySelectorAll('.ph[data-ph]:not([data-mounted])').forEach(el => {
        const p = DB.PH[el.dataset.ph] || DB.PH.gift;
        if (!el.style.background) el.style.background = p.bg;
        if (!el.innerHTML.trim()) el.innerHTML = phInner(el.dataset.ph, el);
        el.dataset.mounted = '1';
      });
    },
    toast(msg, icon) {
      const el = document.getElementById('toast');
      if (!el) return;
      el.innerHTML = (icon ? '<span>' + svg(icon, 18) + '</span>' : '') + '<div>' + msg + '</div>';
      el.classList.add('show');
      clearTimeout(App._tt);
      App._tt = setTimeout(() => el.classList.remove('show'), 1900);
    },
    sheet(title, html) {
      const sh = document.getElementById('sheet'), mk = document.getElementById('mask');
      if (!sh || !mk) return;
      sh.innerHTML = '<button class="sheet-close" data-sheet-close aria-label="关闭"><i data-icon="close" data-size="18"></i></button>' +
        '<div class="sheet-title">' + title + '</div>' + html;
      App.mountIcons(sh); App.mountPh(sh);
      mk.classList.add('show'); sh.classList.add('show');
    },
    closeSheet() {
      const sh = document.getElementById('sheet'), mk = document.getElementById('mask');
      if (sh) sh.classList.remove('show');
      if (mk) mk.classList.remove('show');
    },
    back() {
      // file:// 下 document.referrer 通常为空，不能用它判断是否有上一页
      if (history.length > 1) history.back();
      else location.href = 'home.html';
    },
    productCard(p, opts) {
      const o = opts || {};
      const href = o.href || ('product.html?id=' + p.id);
      return '<a class="prod-card" href="' + href + '">' +
        App.phHtml(p.ph, 'square') +
        '<div class="info"><div class="name">' + p.name + '</div>' +
        '<div class="meta"><div><span class="price sm"><span class="cur">¥</span><span class="num">' + p.price + '</span></span><span class="old-price">¥' + p.old + '</span></div></div>' +
        '<div class="tags"><span class="tag brand">' + p.level + '元档</span>' + (p.tags[0] ? '<span class="tag">' + p.tags[0] + '</span>' : '') + '</div>' +
        '<div class="sales" style="margin-top:5px">已售 ' + p.sales + ' · ' + p.source + '</div></div></a>';
    },
    storeCard(s) {
      return '<a class="store-card" href="store.html?id=' + s.id + '">' + App.phHtml(s.ph, '') +
        '<div class="info"><div class="name ellipsis">' + s.name + '</div>' +
        '<div class="line"><span class="score">★ ' + s.score + '</span><span>' + s.dist + 'km</span><span>' + s.eta + '达</span><span>起送 ¥' + s.min + '</span></div>' +
        '<div class="tags">' + s.tags.map(t => '<span class="tag ' + (t === '同城快送' ? 'brand' : 'green') + '">' + t + '</span>').join('') + '</div>' +
        '</div><span class="li-arrow" style="align-self:center"><i data-icon="right" data-size="16"></i></span></a>';
    },
    // 购物车
    cart() {
      const c = Store.get('cart', null);
      return c === null ? (Store.set('cart', [{ id: 'p1', qty: 1 }, { id: 'p14', qty: 2 }]), Store.get('cart', [])) : c;
    },
    addCart(id, n) {
      const c = App.cart(), hit = c.find(x => x.id === id);
      if (hit) hit.qty += (n || 1); else c.push({ id, qty: n || 1 });
      Store.set('cart', c); App.renderCartBadge();
      App.toast('已加入购物车', 'check');
    },
    cartCount() { return App.cart().reduce((s, x) => s + x.qty, 0); },
    cartTotal() { return App.cart().reduce((s, x) => s + App.product(x.id).price * x.qty, 0); },
    renderCartBadge() {
      const n = App.cartCount();
      document.querySelectorAll('[data-cart-badge]').forEach(el => { el.textContent = n; el.style.display = n ? 'grid' : 'none'; });
      document.querySelectorAll('[data-cart-count]').forEach(el => { el.textContent = n; });
      document.querySelectorAll('[data-cart-total]').forEach(el => { el.textContent = App.cartTotal().toFixed(0); });
    },
    // 区域 / 地址 / 订单
    region() { return byId(DB.REGIONS, Store.get('region', 'covered')); },
    setRegion(id) { Store.set('region', id); },
    addresses() { return Store.get('addresses', DB.ADDRESSES); },
    address(id) { return byId(App.addresses(), id || Store.get('addr', 'ad1')); },
    setAddress(id) { Store.set('addr', id); },
    orders() { return Store.get('newOrders', []).concat(DB.ORDERS); },
    addOrder(o) { Store.set('newOrders', [o].concat(Store.get('newOrders', []))); },
    // 按收货地址判定可用配送方式（文档 5.1 步骤 5，原型采用"自动屏蔽 + 说明"）
    deliveryOptions(addr, products) {
      const sameCity = addr.city === '长沙';
      const all = [
        { id: 'fast', name: '同城快送', desc: '商家自送 / 第三方配送', icon: 'truck' },
        { id: 'pick', name: '到店自提', desc: '凭自提码到店取货', icon: 'store' },
        { id: 'express', name: '快递邮寄', desc: '一件代发 · 全国可达', icon: 'package' }
      ];
      return all.filter(o => {
        if (o.id === 'express') return true;
        if (!sameCity) return false;
        return products.every(p => p.delivery.indexOf(o.id === 'fast' ? '快送' : '自提') >= 0);
      });
    },
    // 分账示意：比例均为会议举例值
    split(total, scene) {
      const r = DB.SETTINGS;
      const platform = +(total * r.platformRate / 100).toFixed(2);
      if (scene === 'merchant') {
        const chain = +(total * r.chainRate / 100).toFixed(2);
        return [
          { who: '总平台抽成', pct: r.platformRate + '%', money: platform },
          { who: '区县连锁店抽成', pct: r.chainRate + '%', money: chain },
          { who: '入驻店铺余额', pct: '余额直达', money: +(total - platform - chain).toFixed(2) }
        ];
      }
      const supply = +(total * 0.7).toFixed(2);
      return [
        { who: '总平台抽成', pct: r.platformRate + '%', money: platform },
        { who: '供应商货款', pct: '示意 70%', money: supply },
        { who: '连锁店余额', pct: '利润留存', money: +(total - platform - supply).toFixed(2) }
      ];
    },
    splitRows(rows) {
      return rows.map(r => '<div class="split-row"><span class="who">' + r.who + '</span><span class="pct">' + r.pct + '</span><span class="money">¥' + r.money.toFixed(2) + '</span></div>').join('');
    },
    validate(form) {
      let ok = true;
      form.querySelectorAll('[data-required]').forEach(el => {
        const bad = !String(el.value || '').trim();
        el.closest('.field') && el.closest('.field').classList.toggle('is-error', bad);
        if (bad) ok = false;
      });
      if (!ok) App.toast('请完整填写必填项', 'warn');
      return ok;
    },
    refresh() { App.mountIcons(); App.mountPh(); App.renderCartBadge(); },
    init(opts) {
      const o = opts || {};
      if (o.tab) document.querySelectorAll('.tabbar a[data-tab]').forEach(a => a.classList.toggle('active', a.dataset.tab === o.tab));
      App.refresh();
    }
  };

  // 事件委托：动态渲染内容同样生效
  document.addEventListener('click', function (e) {
    const t = e.target.closest('[data-toast], [data-back], [data-sheet-close], .switch, .checkbox, .chip, .radio-dot, [data-step], [data-href], .scratch .cover, #mask');
    if (!t) return;
    if (t.id === 'mask') { App.closeSheet(); return; }
    if (t.hasAttribute('data-sheet-close')) { App.closeSheet(); return; }
    if (t.hasAttribute('data-back')) { e.preventDefault(); App.back(); return; }
    if (t.hasAttribute('data-toast')) { App.toast(t.dataset.toast, t.dataset.toastIcon || 'check'); return; }
    if (t.hasAttribute('data-step')) {
      const box = t.closest('[data-stepper]'); if (!box) return;
      const inp = box.querySelector('input'); let n = Number(inp.value) + Number(t.dataset.step);
      n = Math.max(Number(inp.dataset.min || 1), Math.min(Number(inp.dataset.max || 99), n));
      inp.value = n; inp.dispatchEvent(new Event('change', { bubbles: true }));
      return;
    }
    if (t.hasAttribute('data-href')) { location.href = t.dataset.href; return; }
    if (t.classList.contains('switch')) { t.classList.toggle('on'); t.dispatchEvent(new Event('change', { bubbles: true })); return; }
    if (t.classList.contains('checkbox')) { t.classList.toggle('on'); return; }
    if (t.classList.contains('chip')) {
      const group = t.parentElement;
      group.querySelectorAll('.chip').forEach(c => c.classList.remove('active'));
      t.classList.add('active');
      t.dispatchEvent(new CustomEvent('chipchange', { bubbles: true, detail: { value: t.dataset.value } }));
      return;
    }
    if (t.classList.contains('radio-dot')) {
      const group = t.closest('.radio-group') || t.parentElement.parentElement;
      group.querySelectorAll('.radio-dot').forEach(c => c.classList.remove('on'));
      t.classList.add('on');
      t.dispatchEvent(new CustomEvent('radiochange', { bubbles: true, detail: { value: t.dataset.value } }));
      return;
    }
    if (t.classList.contains('cover')) { t.classList.add('off'); t.dispatchEvent(new Event('scratched', { bubbles: true })); return; }
  });

  window.App = App;
  document.addEventListener('DOMContentLoaded', function () {
    App.refresh();
    // 状态栏电量/信号由模板静态绘制，此处仅保证图标挂载
  });
})();
