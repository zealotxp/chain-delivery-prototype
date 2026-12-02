# -*- coding: utf-8 -*-
"""连锁同城配送小程序 · HTML 多页面原型构建脚本
运行：python3 build_pages.py
产物：每个主要页面一个独立 .html 文件，浏览器直接打开即可预览。
"""
import os
import re

BASE = os.path.dirname(os.path.abspath(__file__))

STATUS = '''<div class="statusbar"><span>9:41</span><span class="sb-right"><span class="sig"><i></i><i></i><i></i><i></i></span><span>5G</span><span class="bat"></span></span></div>'''

TABBAR = '''<nav class="tabbar">
<a data-tab="home" href="home.html"><i data-icon="home"></i><span>首页</span></a>
<a data-tab="category" href="category.html"><i data-icon="grid"></i><span>分类</span></a>
<a data-tab="nearby" href="nearby.html"><i data-icon="nearby"></i><span>附近快送</span></a>
<a data-tab="life" href="life.html"><i data-icon="life"></i><span>生活区</span></a>
<a data-tab="mine" href="mine.html"><i data-icon="mine"></i><span>我的</span></a>
</nav>'''

STAGE_NOTE = '''<div class="stage-note"><b>连锁同城配送小程序 · 交互原型</b>
基于《软件开发需求文档 V1.0》制作。桌面端以手机框模拟微信小程序，手机端自动全屏。
<br><br>五底栏、页面跳转、表单、列表、按钮反馈均可点击体验；数据为本地模拟数据，无需联网、无需服务端。
<br><a class="mini-link" href="index.html">← 返回原型总览</a></div>'''

TMPL = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no">
<meta name="theme-color" content="#E8552F">
<title>__TITLE__ · 连锁同城配送小程序原型</title>
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<div class="stage">
  <div class="phone"><div class="screen">
    __STATUS__
    __NAV__
    <div class="page__PAGECLS__">
__BODY__
    </div>
__FOOTER____FAB____TABBAR__    <div class="mask" id="mask"></div>
    <div class="sheet" id="sheet"></div>
    <div class="toast" id="toast"></div>
  </div></div>
  __STAGE_NOTE__
</div>
<script src="assets/data.js"></script>
<script src="assets/app.js"></script>
<script>
App.init(__OPTS__);
__JS__
</script>
</body>
</html>
'''

PAGES = []
def page(file, title, body, opts=None, js='', footer='', fab=''):
    PAGES.append(dict(file=file, title=title, body=body, opts=opts or {}, js=js, footer=footer, fab=fab))

# ---------------------------------------------------------------- 首页
page('home.html', '首页', r'''
<div class="hero-wrap">
  <div class="ph hero" data-ph="meat"></div>
  <div class="hero-mask"></div>
  <div class="hero-top">
    <a href="location.html" style="background:rgba(0,0,0,.34);padding:6px 11px;border-radius:999px;display:flex;align-items:center;gap:5px;font-size:11px;color:#fff"><i data-icon="location" data-size="14"></i><span id="heroStore">长沙岳麓连锁店 · 1.2km</span></a>
    <a href="location.html" style="color:#fff;font-size:11px;background:rgba(0,0,0,.34);padding:6px 11px;border-radius:999px">切换</a>
  </div>
  <div class="hero-bottom">
    <div class="tiny" style="letter-spacing:2px;opacity:.88">01 / 本店精选 · 地方风味</div>
    <div class="hero-title">一口腊味<br>是湘西的冬天</div>
    <div class="hero-sub">连锁店自主筛选精品 · 供应链一件代发</div>
    <a class="hero-cta" href="product.html?id=p1">看看这味 <i data-icon="right" data-size="13"></i></a>
  </div>
</div>
<div class="swipe-hint"><i data-icon="up" data-size="16"></i><span>上滑浏览 · 下方还有 3 层精品</span></div>
<div id="towers"></div>
<div style="padding:16px 16px 6px">
  <a class="card" href="gift-zone.html" style="display:flex;align-items:center;gap:12px;padding:14px">
    <div class="ph round" data-ph="gift" style="width:48px;height:48px"></div>
    <div class="grow"><div class="b">不知道送什么？去送礼专区</div><div class="small muted" style="margin-top:3px">按预算档位 + 收礼人标签，直接给方案</div></div>
    <i data-icon="right" data-size="16"></i>
  </a>
</div>
<div style="padding:6px 16px 24px"><div class="notice info"><i data-icon="info"></i><span>首页仅展示本店自主筛选的精品（自有 + 供应链），采用塔层式纵向浏览；首屏大图约占 70%，底部留白引导上滑。</span></div></div>
''', {'tab': 'home', 'back': False}, r'''
const r = App.region();
document.getElementById('heroStore').textContent = r.store + ' · ' + r.dist;
document.getElementById('towers').innerHTML = DB.TOWERS.map((t, i) =>
  '<section class="tower"><div class="tower-head"><div><div class="t">' + t.title + '</div><div class="d">' + t.desc + '</div></div><div class="idx">LAYER 0' + (i+1) + '</div></div>' +
  '<div class="prod-grid">' + t.items.map(id => App.productCard(App.product(id))).join('') + '</div></section>').join('');
App.refresh();
''', fab='''<a class="fab-cart" href="cart.html"><i data-icon="cart" data-size="22"></i><span class="dot" data-cart-badge style="position:absolute;top:-2px;right:-2px;min-width:17px;height:17px;line-height:17px;border-radius:999px;background:#E34D4D;color:#fff;font-size:10px;text-align:center">0</span></a>''')

# ---------------------------------------------------------------- 分类
page('category.html', '分类', r'''
<div class="cat-layout" style="height:100%">
  <div class="cat-side" id="catSide"></div>
  <div class="cat-main">
    <div style="padding:12px 12px 4px"><a class="search-box" href="search.html"><i data-icon="search"></i><span class="muted small">搜索土特产 / 礼品 / 门店</span></a></div>
    <div class="chips" style="padding:8px 12px">
      <a class="chip" href="gift-zone.html?level=100">100元档</a>
      <a class="chip" href="gift-zone.html?level=200">200元档</a>
      <a class="chip" href="gift-zone.html?level=300">300元档</a>
      <a class="chip" href="gift-zone.html?level=500">500元档</a>
    </div>
    <div class="section-head" style="padding:8px 12px 8px"><h3 id="catTitle">全部分类</h3><span class="small muted" id="catCount"></span></div>
    <div class="prod-grid" style="padding:0 12px" id="catGrid"></div>
    <div style="padding:12px"><div class="notice"><i data-icon="info"></i><span>分类页呈现连锁店全部上架商品（自有 + 全国供应链），以快递邮寄 / 一件代发为主。上下架由连锁店自主决定。</span></div></div>
  </div>
</div>
''', {'tab': 'category', 'back': False}, r'''
let cur = App.q('cat') || 'all';
document.getElementById('catSide').innerHTML = DB.CATEGORIES.map(c =>
  '<a href="#" data-cat="' + c.id + '" class="' + (c.id === cur ? 'active' : '') + '">' + c.name + '</a>').join('');
function renderCat(cat) {
  cur = cat;
  document.querySelectorAll('#catSide a').forEach(a => a.classList.toggle('active', a.dataset.cat === cat));
  const c = DB.CATEGORIES.find(x => x.id === cat);
  document.getElementById('catTitle').textContent = c.name;
  let list = cat === 'all' ? DB.PRODUCTS : DB.PRODUCTS.filter(p => p.cat === cat || (cat === 'gift' && p.tags.length));
  if (cat === 'gift') list = DB.PRODUCTS.filter(p => p.tags.some(t => t.indexOf('送') >= 0));
  document.getElementById('catCount').textContent = list.length + ' 件商品';
  document.getElementById('catGrid').innerHTML = list.map(p => App.productCard(p)).join('') ||
    '<div class="empty" style="grid-column:1/-1"><div class="t">该分类暂无上架商品</div></div>';
  App.refresh();
}
document.getElementById('catSide').addEventListener('click', e => {
  const a = e.target.closest('[data-cat]'); if (!a) return; e.preventDefault(); renderCat(a.dataset.cat);
});
renderCat(cur);
''')

# ---------------------------------------------------------------- 附近快送
page('nearby.html', '附近快送', r'''
<div id="nearbyTop"></div>
<div id="nearbyContent"></div>
''', {'tab': 'nearby', 'back': False}, r'''
const r = App.region();
const topBox = document.getElementById('nearbyTop'), box = document.getElementById('nearbyContent');
if (r.id === 'uncovered') {
  topBox.innerHTML = '<div class="pad"><div class="notice warn"><i data-icon="warn"></i><span>当前定位：' + r.name + '。该区县暂未布局连锁店，按会议二决议不跳转总平台商品页，仅展示招商提示。</span></div></div>';
  box.innerHTML =
    '<div class="card" style="margin:4px 16px 14px;overflow:hidden"><div class="invest-hero"><div class="ph round" data-ph="town"></div><div class="t">' + r.name + '正在招商</div><div class="d small" style="margin-top:8px;opacity:.9">每区县仅设 1 家连锁店 · 区域独家运营</div></div>' +
    '<div class="card-pad"><div class="b">成为' + r.name + '连锁店运营商</div><div class="small muted" style="margin-top:6px;line-height:1.8">独立经营、独立核算；自主设计区域页面、自主上下架商品；招募本地商户入驻附近快送；收益来自商品销售利润与商户抽成。</div>' +
    '<div class="btn-row" style="margin-top:14px"><a class="btn line" href="location.html">切换定位</a><a class="btn" href="investment.html">查看招商详情</a></div></div></div>' +
    '<div class="section-head"><h3>入驻商户申请</h3></div><div class="pad" style="padding-top:0"><a class="list-item card" href="merchant-join.html"><span class="li-icon"><i data-icon="store"></i></span><span class="grow"><span class="b">我是本地商户，申请入驻</span><div class="li-sub">食品 / 土特产类目，需支持同城快送</div></span><span class="li-arrow"><i data-icon="right"></i></span></a></div>';
} else {
  topBox.innerHTML = '<div class="status-hero" style="padding:18px 16px"><div class="t">附近快送 · 就近送达</div><div class="d">当前匹配：' + r.store + ' 旗下 ' + DB.STORES.length + ' 家入驻门店（含连锁店自有店铺）</div></div>' +
    '<div class="chips" id="storeChips"><span class="chip active" data-value="all">全部</span><span class="chip" data-value="fast">支持快送</span><span class="chip" data-value="pick">支持自提</span><span class="chip" data-value="dist">3km 内</span></div>' +
    '<div class="pad" style="padding-top:0"><div class="notice brand"><i data-icon="location"></i><span>按实时定位匹配唯一区县连锁店，不展示"附近所有店铺任选"列表；走到哪个区县即看到哪个区县的门店。</span></div></div>' +
    '<div class="section-head" style="padding-top:2px"><h3>入驻门店</h3><span class="small muted" id="storeCount"></span></div>';
  let filter = 'all';
  function renderStores() {
    let list = DB.STORES.filter(s => filter === 'all' ? true : filter === 'dist' ? s.dist <= 3 : s.tags.some(t => t.indexOf(filter === 'fast' ? '快送' : '自提') >= 0));
    document.getElementById('storeCount').textContent = list.length + ' 家';
    box.innerHTML = list.map(s => App.storeCard(s)).join('') || '<div class="empty"><div class="t">暂无符合条件的门店</div></div>';
    App.refresh();
  }
  document.getElementById('storeChips').addEventListener('chipchange', e => { filter = e.detail.value; renderStores(); });
  renderStores();
}
App.refresh();
''')

# ---------------------------------------------------------------- 生活区
page('life.html', '生活区', r'''
<div class="status-hero" style="background:linear-gradient(135deg,#3B7A6B,#7CA98A);padding:18px 16px">
  <div class="t">生活区</div><div class="d">当地旅游 · 美食 · 人文特产，纯官方图文展示</div>
</div>
<div class="pad"><div class="notice green"><i data-icon="shield"></i><span>本栏目仅由平台 / 当地连锁店官方发布，不开放用户发帖与评论，不承载交易功能（规避内容监管与社区资质要求）。</span></div></div>
<div class="section-head"><h3>官方推荐</h3><span class="small muted">4 篇图文</span></div>
<div id="articleList"></div>
<div style="padding:6px 16px 24px"><div class="small muted center">可对接当地文旅部门，免费接入官方宣传内容</div></div>
''', {'tab': 'life', 'back': False}, r'''
document.getElementById('articleList').innerHTML = DB.ARTICLES.map(a =>
  '<a class="article-card" href="life-detail.html?id=' + a.id + '">' + App.phHtml(a.ph, 'wide') +
  '<div class="txt"><div class="t">' + a.title + '</div><div class="d ellipsis">' + a.summary + '</div>' +
  '<div class="row between" style="margin-top:9px"><span class="tag green">官方发布</span><span class="tiny muted">' + a.date + '</span></div></div></a>').join('');
App.refresh();
''')

# ---------------------------------------------------------------- 我的
page('mine.html', '我的', r'''
<div class="mine-head"><div class="avatar">👤</div><div class="grow"><div class="n">王先生</div><div class="d">微信用户 · 长沙岳麓连锁店会员</div></div><a href="location.html" style="opacity:.9"><i data-icon="location" data-size="20"></i></a></div>
<div class="order-entries">
  <a href="orders.html?status=待付款"><i data-icon="wallet"></i>待付款</a>
  <a href="orders.html?status=待发货"><i data-icon="package"></i>待发货</a>
  <a href="orders.html?status=待收货"><i data-icon="truck"></i>待收货<span class="cnt">2</span></a>
  <a href="orders.html?status=已完成"><i data-icon="check"></i>已完成</a>
</div>
<div class="pad"><a class="card" style="display:flex;align-items:center;gap:12px;padding:14px" href="orders.html"><span class="li-icon"><i data-icon="list"></i></span><span class="grow b">我的订单</span><span class="small muted">查看全部</span><i data-icon="right" data-size="16"></i></a></div>
<div class="pad" style="padding-top:0"><div class="list">
  <a class="list-item" href="address.html"><span class="li-icon"><i data-icon="location"></i></span><span class="grow b">收货地址</span><span class="li-arrow"><i data-icon="right"></i></span></a>
  <a class="list-item" href="cart.html"><span class="li-icon"><i data-icon="cart"></i></span><span class="grow b">购物车</span><span class="small muted" data-cart-count>0</span><span class="li-arrow"><i data-icon="right"></i></span></a>
  <a class="list-item" href="gift-card.html"><span class="li-icon"><i data-icon="card"></i></span><span class="grow b">我的礼品卡</span><span class="small muted">3 张</span><span class="li-arrow"><i data-icon="right"></i></span></a>
  <a class="list-item" href="gift-book.html"><span class="li-icon"><i data-icon="book"></i></span><span class="grow b">礼品册兑换</span><span class="small muted">扫码 / 刮码</span><span class="li-arrow"><i data-icon="right"></i></span></a>
  <a class="list-item" href="gift-receive.html"><span class="li-icon"><i data-icon="gift"></i></span><span class="grow b">我收到的礼物</span><span class="li-arrow"><i data-icon="right"></i></span></a>
</div></div>
<div class="pad" style="padding-top:0"><div class="list">
  <a class="list-item" href="merchant-join.html"><span class="li-icon"><i data-icon="store"></i></span><span class="grow b">商户入驻申请</span><span class="li-arrow"><i data-icon="right"></i></span></a>
  <a class="list-item" href="location.html"><span class="li-icon"><i data-icon="refresh"></i></span><span class="grow b">定位 / 区县演示切换</span><span class="li-arrow"><i data-icon="right"></i></span></a>
  <a class="list-item" href="index.html"><span class="li-icon"><i data-icon="info"></i></span><span class="grow b">原型总览与需求假设</span><span class="li-arrow"><i data-icon="right"></i></span></a>
</div></div>
<div style="padding:4px 16px 24px" class="small muted center">乡味直达 · V1.0 交互原型（演示数据）</div>
''', {'tab': 'mine', 'back': False}, r'''
App.renderCartBadge();
''')

# ---------------------------------------------------------------- 搜索
page('search.html', '搜索', r'''
<div class="pad" style="display:flex;gap:10px;align-items:center"><div class="search-box grow"><i data-icon="search"></i><input id="kw" placeholder="搜索商品 / 门店 / 送礼档位" autocomplete="off"></div><a class="btn sm ghost" href="category.html">取消</a></div>
<div class="pad" style="padding-top:2px"><div class="small muted b">热门搜索</div><div class="chips" style="padding:8px 0" id="hot">
  <span class="chip" data-kw="腊肉">腊肉</span><span class="chip" data-kw="茶">茶叶</span><span class="chip" data-kw="200">200元档</span><span class="chip" data-kw="送长辈">送长辈</span><span class="chip" data-kw="糕点">糕点</span>
</div></div>
<div class="section-head"><h3>搜索结果</h3><span class="small muted" id="cnt"></span></div>
<div class="prod-grid" id="result"></div>
''', {'back': True}, r'''
function doSearch(k) {
  const list = DB.PRODUCTS.filter(p => (p.name + p.sub + p.tags.join('') + p.level + p.source).indexOf(k) >= 0);
  document.getElementById('cnt').textContent = k ? list.length + ' 件' : '全部商品 ' + list.length + ' 件';
  document.getElementById('result').innerHTML = list.map(p => App.productCard(p)).join('') || '<div class="empty" style="grid-column:1/-1"><div class="ph square" data-ph="gift"></div><div class="t">没有找到相关商品</div><div class="d">换个关键词试试</div></div>';
  App.refresh();
}
document.getElementById('kw').addEventListener('input', e => doSearch(e.target.value.trim()));
document.getElementById('hot').addEventListener('click', e => {
  const c = e.target.closest('[data-kw]'); if (!c) return;
  document.getElementById('kw').value = c.dataset.kw; doSearch(c.dataset.kw);
});
doSearch('');
''')

# ---------------------------------------------------------------- 商品详情
page('product.html', '商品详情', r'''
<div id="detail"></div>
''', {'back': True}, r'''
const p = App.product(App.q('id') || 'p1');
document.getElementById('detail').innerHTML =
  App.phHtml(p.ph, 'wide') +
  '<div class="card" style="margin:10px 16px;border-radius:12px"><div class="card-pad">' +
  '<div class="between"><div class="price"><span class="cur">¥</span><span class="num">' + p.price + '</span></div><span class="old-price">¥' + p.old + '</span><span class="small muted grow" style="text-align:right">已售 ' + p.sales + '</span></div>' +
  '<div style="font-size:17px;font-weight:700;margin-top:8px">' + p.name + '</div><div class="small muted" style="margin-top:4px">' + p.sub + '</div>' +
  '<div style="display:flex;gap:6px;flex-wrap:wrap;margin-top:10px"><span class="tag brand">' + p.level + ' 元档</span>' + p.tags.map(t => '<span class="tag gold">' + t + '</span>').join('') + '<span class="tag">' + p.source + '</span></div>' +
  '</div></div>' +
  '<div class="card" style="margin:10px 16px"><div class="list-item"><span class="li-icon"><i data-icon="truck"></i></span><span class="grow"><span class="b small">配送方式</span><div class="li-sub">' + p.delivery.join(' / ') + ' · 以收货地址判定可用方式</div></span></div>' +
  '<a class="list-item" href="address.html"><span class="li-icon"><i data-icon="location"></i></span><span class="grow"><span class="b small">收货地址</span><div class="li-sub">支持填写异地亲友地址（异地代买）</div></span><span class="li-arrow"><i data-icon="right"></i></span></a>' +
  '<a class="list-item" href="nearby.html"><span class="li-icon"><i data-icon="store"></i></span><span class="grow"><span class="b small">销售方</span><div class="li-sub">' + (p.source === '本地商户' ? '阿婆土菜坊（岳麓店）· 入驻商户' : DB.SETTINGS.chainName) + '</div></span><span class="li-arrow"><i data-icon="right"></i></span></a></div>' +
  '<div class="card" style="margin:10px 16px"><div class="card-pad"><div class="b">商品详情</div><div class="small muted" style="margin-top:8px;line-height:1.9">' +
  '产地直采，统一归集至供应链商品资料库，由本区县连锁店提调上架。商品标注价格档位与适用人群标签，用于送礼专区筛选推荐。<br>供应链商品默认快递邮寄 / 一件代发；门店自行采购入库后方可纳入同城快送。</div>' +
  '<div class="ph wide" data-ph="' + p.ph + '" style="margin-top:12px"></div></div></div>' +
  '<div style="margin:10px 16px"><a class="card" style="display:flex;align-items:center;gap:12px;padding:14px" href="gift-send.html?id=' + p.id + '"><span class="li-icon"><i data-icon="gift"></i></span><span class="grow"><span class="b">买来送朋友</span><div class="li-sub">付款后转发页面，收礼人自己填地址</div></span><i data-icon="right" data-size="16"></i></a></div>' +
  '<div style="padding:0 16px 20px"><div class="notice"><i data-icon="info"></i><span>原型假设：购物车入口放在商品详情页底栏与首页右下悬浮按钮；文档对此标记为待补充。</span></div></div>';
document.getElementById('addBtn').addEventListener('click', () => App.addCart(p.id, 1));
document.getElementById('buyBtn').addEventListener('click', () => { App.addCart(p.id, 1); location.href = 'order-confirm.html'; });
App.refresh();
''', footer='''<div class="footer-bar">
<a class="icon-btn" href="cart.html" style="position:relative"><i data-icon="cart" data-size="19"></i><span class="dot" data-cart-badge style="position:absolute;top:-3px;right:-3px;min-width:16px;height:16px;line-height:16px;border-radius:999px;background:#E34D4D;color:#fff;font-size:10px;text-align:center">0</span></a>
<button class="icon-btn" data-toast="已为您接入在线客服（原型演示）" data-toast-icon="service"><i data-icon="service" data-size="19"></i></button>
<button class="btn ghost" id="addBtn">加入购物车</button>
<button class="btn" id="buyBtn">立即购买</button>
</div>''')

# ---------------------------------------------------------------- 购物车
page('cart.html', '购物车', r'''
<div class="pad" style="padding-bottom:0"><div class="notice brand"><i data-icon="cart"></i><span>原型假设：购物车入口位于首页右下悬浮按钮、商品详情底栏与「我的」页，对应文档待补充项 #9。</span></div></div>
<div id="cartList"></div>
<div class="section-head"><h3>为你推荐</h3></div>
<div class="prod-grid" id="recommend"></div>
''', {'back': True}, r'''
function renderCart() {
  const c = App.cart();
  const box = document.getElementById('cartList');
  if (!c.length) {
    box.innerHTML = '<div class="empty"><div class="ph square" data-ph="cart"></div><div class="t">购物车还是空的</div><div class="d">去逛逛本店精品吧</div><a class="btn sm ghost" style="margin-top:14px" href="home.html">去首页</a></div>';
  } else {
    box.innerHTML = '<div style="padding:10px 16px 0"><div class="card">' + c.map(x => {
      const p = App.product(x.id);
      return '<div class="prod-row" style="border-radius:0"><span class="checkbox on" data-check="' + p.id + '"><i data-icon="check"></i></span>' +
        '<div class="ph" data-ph="' + p.ph + '" style="width:76px;height:76px;flex:0 0 76px;background:' + DB.PH[p.ph].bg + '"></div>' +
        '<div class="info"><div><div class="b small ellipsis">' + p.name + '</div><div class="tiny muted" style="margin-top:3px">' + p.source + ' · ' + p.delivery.join('/') + '</div></div>' +
        '<div class="between"><span class="price sm"><span class="cur">¥</span><span class="num">' + p.price + '</span></span>' +
        '<span class="row" style="gap:8px"><span class="stepper" data-stepper data-id="' + p.id + '"><button data-step="-1">−</button><input value="' + x.qty + '" readonly data-min="1"><button data-step="1">+</button></span>' +
        '<button class="tiny muted" data-del="' + p.id + '"><i data-icon="trash" data-size="15"></i></button></span></div></div></div>';
    }).join('') + '</div></div>';
  }
  document.getElementById('recommend').innerHTML = DB.PRODUCTS.slice(4, 8).map(p => App.productCard(p)).join('');
  App.renderCartBadge(); App.mountIcons(); App.mountPh();
}
document.getElementById('cartList').addEventListener('click', e => {
  const del = e.target.closest('[data-del]');
  if (del) { App.Store.set('cart', App.cart().filter(x => x.id !== del.dataset.del)); renderCart(); App.toast('已移出购物车'); }
});
document.getElementById('cartList').addEventListener('change', e => {
  const box = e.target.closest('[data-stepper]'); if (!box) return;
  const c = App.cart(), hit = c.find(x => x.id === box.dataset.id);
  if (hit) { hit.qty = Number(box.querySelector('input').value); App.Store.set('cart', c); App.renderCartBadge(); }
});
renderCart();
''', footer='''<div class="footer-bar"><div class="footer-price"><div class="v">¥<span data-cart-total>0</span></div><div class="t">合计（不含运费）</div></div><a class="btn lg" href="order-confirm.html">去结算</a></div>''')

# ---------------------------------------------------------------- 确认订单
page('order-confirm.html', '确认订单', r'''
<div class="pad"><a class="card" id="addrCard" href="address.html?select=1&amp;return=order-confirm.html" style="display:flex;gap:10px;padding:14px;align-items:center"></a></div>
<div class="pad" style="padding-top:0"><div class="card"><div class="section-head" style="padding:12px 14px 6px"><h3 style="font-size:14px">商品清单</h3></div><div id="confirmItems"></div></div></div>
<div class="pad" style="padding-top:0"><div class="card"><div class="card-pad" style="padding-bottom:6px"><div class="b">配送方式</div><div class="small muted" style="margin-top:3px">系统按收货地址自动判定可用方式</div></div><div class="radio-group" id="deliveryBox" style="padding:0 16px 12px"></div><div id="deliveryTip" style="padding:0 16px 14px"></div></div></div>
<div class="pad" style="padding-top:0"><div class="card card-pad"><div class="field" style="padding:0 0 10px;border:0"><label>订单备注</label><input id="remark" placeholder="选填：口味、送达时间等"></div><div class="divider" style="margin:0 0 8px"></div><div class="amount-rows" id="amount"></div></div></div>
<div class="pad" style="padding-top:0"><div class="notice green"><i data-icon="shield"></i><span><b>资金合规</b>：付款即由第三方分账通道实时拆分，平台、连锁店、供应商、商户按预设比例直达各自账户，总平台不经手交易资金（规避二清）。</span></div></div>
''', {'back': True}, r'''
const addr = App.address();
const items = App.cart().length ? App.cart() : [{ id: 'p1', qty: 1 }];
const goods = items.map(x => ({ p: App.product(x.id), qty: x.qty }));
const goodsTotal = goods.reduce((s, x) => s + x.p.price * x.qty, 0);
const opts = App.deliveryOptions(addr, goods.map(x => x.p));
let chosen = opts[0] && opts[0].id;
document.getElementById('addrCard').innerHTML = '<span class="li-icon"><i data-icon="location"></i></span><span class="grow"><div><span class="b">' + addr.name + ' ' + addr.phone + '</span>' + (addr.def ? '<span class="tag brand" style="margin-left:6px">默认</span>' : '') + '</div><div class="li-sub">' + addr.region + ' ' + addr.detail + '</div></span><span class="li-arrow"><i data-icon="right"></i></span>';
document.getElementById('confirmItems').innerHTML = goods.map(x =>
  '<div class="prod-row" style="padding:10px 14px"><div class="ph" data-ph="' + x.p.ph + '" style="width:60px;height:60px;flex:0 0 60px;background:' + DB.PH[x.p.ph].bg + '"></div>' +
  '<div class="info"><div class="b small ellipsis">' + x.p.name + '</div><div class="tiny muted">' + x.p.source + '</div><div class="between"><span class="price sm"><span class="cur">¥</span><span class="num">' + x.p.price + '</span></span><span class="small muted">×' + x.qty + '</span></div></div></div>').join('');
const names = { fast: '同城快送', pick: '到店自提', express: '快递邮寄' };
const descs = { fast: '商家自送 / 第三方配送 · 约 30 分钟', pick: '凭自提码到店取货 · 免运费', express: '供应链一件代发 · 全国可达' };
document.getElementById('deliveryBox').innerHTML = opts.map((o, i) =>
  '<label class="radio-line" style="border-top:' + (i ? '1px solid var(--line)' : '0') + '"><span class="radio-dot ' + (i === 0 ? 'on' : '') + '" data-value="' + o.id + '"></span><span class="grow"><span class="b small">' + o.name + '</span><div class="tiny muted">' + o.desc + '</div></span><span class="tag ' + (o.id === 'fast' ? 'brand' : 'gray') + '">' + (o.id === 'express' ? '¥8' : '¥0') + '</span></label>').join('');
document.getElementById('deliveryTip').innerHTML = opts.length < 3
  ? '<div class="notice warn"><i data-icon="warn"></i><span>' + (addr.city !== '长沙'
      ? '收货地址在 ' + addr.city + '，与门店不同城，已自动屏蔽同城快送与到店自提，仅保留快递邮寄（原型采用「自动屏蔽 + 说明」方案，对应待确认项 #10）。'
      : '当前商品含供应链一件代发商品（仅支持快递），已自动屏蔽同城快送与到店自提；需要快送请到「附近快送」下单。') + '</span></div>'
  : '<div class="small muted">人在外地也可为本地亲友代买：以交货地址为中心判定，与下单人当前站位无关。</div>';
let freight = chosen === 'express' ? 8 : 0;
function renderAmount() {
  document.getElementById('amount').innerHTML =
    '<div class="arow"><span>商品金额</span><span class="v">¥' + goodsTotal.toFixed(2) + '</span></div>' +
    '<div class="arow"><span>配送费（' + names[chosen] + '）</span><span class="v">¥' + freight.toFixed(2) + '</span></div>' +
    '<div class="arow"><span>优惠</span><span class="v">-¥0.00</span></div>' +
    '<div class="arow total"><span>应付合计</span><span class="v">¥' + (goodsTotal + freight).toFixed(2) + '</span></div>';
  document.getElementById('footTotal').textContent = (goodsTotal + freight).toFixed(0);
}
document.getElementById('deliveryBox').addEventListener('radiochange', e => { chosen = e.detail.value; freight = chosen === 'express' ? 8 : 0; renderAmount(); });
renderAmount();
document.getElementById('submitOrder').addEventListener('click', () => {
  const no = 'CD' + Date.now().toString().slice(-10);
  const total = goodsTotal + freight;
  const scene = goods.some(x => x.p.source === '本地商户') ? 'merchant' : 'chain';
  App.addOrder({ id: 'n' + no, no, status: '待发货', type: names[chosen], products: goods.map(x => x.p.id), total, time: new Date().toLocaleString('zh-CN'), from: DB.SETTINGS.chainName, express: '', new: true, scene });
  App.Store.set('lastOrder', { no, total, scene, goods: goods.map(x => ({ name: x.p.name, qty: x.qty, price: x.p.price })) });
  App.sheet('确认支付', '<div class="center" style="padding:6px 0 16px"><div class="tiny muted">订单号 ' + no + '</div><div class="price" style="margin:8px 0"><span class="cur">¥</span><span class="num" style="font-size:30px">' + total.toFixed(2) + '</span></div><div class="small muted">微信支付（模拟）· 付款即实时分账</div></div><button class="btn block lg" id="payNow">确认付款 ¥' + total.toFixed(2) + '</button>');
  document.getElementById('payNow').addEventListener('click', () => {
    App.Store.set('cart', []);
    location.href = 'pay-result.html?no=' + no + '&total=' + total + '&scene=' + scene;
  });
});
App.refresh();
''', footer='''<div class="footer-bar"><div class="footer-price"><div class="v">¥<span id="footTotal">0</span></div><div class="t">应付合计</div></div><button class="btn lg" id="submitOrder">提交订单</button></div>''')

# ---------------------------------------------------------------- 支付结果 / 分账
page('pay-result.html', '支付成功', r'''
<div class="result-icon"><i data-icon="check" data-size="40"></i></div>
<div class="center"><div class="b" style="font-size:18px">支付成功</div><div class="small muted" style="margin-top:5px">订单号 <span id="no"></span></div><div class="price" style="margin-top:10px"><span class="cur">¥</span><span class="num" id="total"></span></div></div>
<div class="card" style="margin:18px 16px 0"><div class="card-pad"><div class="between"><div class="b">实时分账明细</div><span class="tag green">已完成</span></div><div class="small muted" style="margin:5px 0 10px">付款即拆分，资金全程不经平台账户</div><div id="split"></div></div></div>
<div class="pad"><div class="notice info"><i data-icon="info"></i><span>分账比例取会议举例值（平台 2%、连锁店对商户 10%，供应商货款为示意值），正式比例待双方确认。第三方分账通道由平台统一对接。</span></div></div>
<div class="pad" style="padding-top:4px"><div class="steps"><div class="step done"><div class="circle">1</div>用户付款</div><div class="step done"><div class="circle">2</div>实时分账</div><div class="step"><div class="circle">3</div>履约配送</div><div class="step"><div class="circle">4</div>确认收货</div></div></div>
<div class="pad"><div class="btn-row"><a class="btn line" href="home.html">返回首页</a><a class="btn" href="orders.html">查看订单</a></div></div>
<div class="pad" style="padding-top:0"><a class="btn block ghost" href="gift-send.html">把这份好礼也送给朋友 →</a></div>
''', {'back': False}, r'''
document.getElementById('no').textContent = App.q('no') || 'CD202612020099';
const total = Number(App.q('total') || 268);
document.getElementById('total').textContent = total.toFixed(2);
document.getElementById('split').innerHTML = App.splitRows(App.split(total, App.q('scene') === 'merchant' ? 'merchant' : 'chain'));
App.refresh();
''')

# ---------------------------------------------------------------- 订单列表
page('orders.html', '我的订单', r'''
<div class="chips" id="statusChips" style="background:#fff;margin-bottom:10px">
  <span class="chip active" data-value="全部">全部</span><span class="chip" data-value="待付款">待付款</span><span class="chip" data-value="待发货">待发货</span><span class="chip" data-value="待收货">待收货</span><span class="chip" data-value="配送中">配送中</span><span class="chip" data-value="已完成">已完成</span>
</div>
<div id="orderList"></div>
''', {'back': True}, r'''
let cur = App.q('status') || '全部';
function renderOrders() {
  document.querySelectorAll('#statusChips .chip').forEach(c => c.classList.toggle('active', c.dataset.value === cur));
  const list = App.orders().filter(o => cur === '全部' || o.status === cur);
  document.getElementById('orderList').innerHTML = list.map(o =>
    '<div class="card" style="margin:0 16px 10px"><div class="card-pad" style="padding:12px 14px"><div class="between"><span class="small muted">' + o.no + '</span><span class="tag ' + (o.status === '已完成' ? 'gray' : 'brand') + '">' + o.status + '</span></div>' +
    o.products.map(id => { const p = App.product(id); return '<div class="row" style="gap:10px;padding:10px 0 0"><div class="ph" data-ph="' + p.ph + '" style="width:56px;height:56px;flex:0 0 56px;background:' + DB.PH[p.ph].bg + '"></div><div class="grow"><div class="b small ellipsis">' + p.name + '</div><div class="tiny muted">' + o.from + ' · ' + o.type + '</div></div><span class="price sm"><span class="cur">¥</span><span class="num">' + p.price + '</span></span></div>'; }).join('') +
    '<div class="between" style="margin-top:12px"><span class="tiny muted">' + o.time + '</span><span class="small">合计 <b class="price">¥' + o.total + '</b></span></div>' +
    '<div class="row" style="justify-content:flex-end;gap:8px;margin-top:10px"><a class="btn sm line" href="order-detail.html?id=' + o.id + '">查看详情</a>' +
    (o.status === '待付款' ? '<button class="btn sm" data-toast="原型演示：调起微信支付">去支付</button>' : '<a class="btn sm ghost" href="category.html">再次购买</a>') + '</div></div></div>').join('') ||
    '<div class="empty"><div class="ph square" data-ph="box"></div><div class="t">暂无' + cur + '订单</div><div class="d">去首页挑点本地好货吧</div></div>';
  App.refresh();
}
document.getElementById('statusChips').addEventListener('chipchange', e => { cur = e.detail.value; renderOrders(); });
renderOrders();
''')

# ---------------------------------------------------------------- 订单详情
page('order-detail.html', '订单详情', r'''
<div id="od"></div>
''', {'back': True}, r'''
const o = App.orders().find(x => x.id === (App.q('id') || 'o1')) || App.orders()[0];
const addr = App.address();
document.getElementById('od').innerHTML =
  '<div class="status-hero"><div class="t">' + o.status + '</div><div class="d">' + (o.type === '快递邮寄' ? '快递一件代发，预计 2—3 天送达' : o.type === '同城快送' ? '商家正在配送，预计 30 分钟内送达' : '凭自提码到店取货') + '</div></div>' +
  '<div class="pad"><div class="card card-pad"><div class="steps"><div class="step done"><div class="circle">1</div>下单</div><div class="step done"><div class="circle">2</div>付款分账</div><div class="step ' + (['待收货','配送中','已完成'].indexOf(o.status) >= 0 ? 'done' : '') + '"><div class="circle">3</div>发货</div><div class="step ' + (o.status === '已完成' ? 'done' : '') + '"><div class="circle">4</div>完成</div></div>' +
  '<div class="divider"></div><div class="row" style="gap:8px"><i data-icon="truck" data-size="17"></i><span class="grow small">' + (o.express || '物流信息更新中') + '</span><span class="tag">' + o.type + '</span></div></div></div>' +
  '<div class="pad" style="padding-top:0"><div class="card card-pad"><div class="b small">' + addr.name + ' ' + addr.phone + '</div><div class="small muted" style="margin-top:4px">' + addr.region + ' ' + addr.detail + '</div></div></div>' +
  '<div class="pad" style="padding-top:0"><div class="card"><div class="section-head" style="padding:12px 14px 6px"><h3 style="font-size:14px">' + o.from + '</h3></div>' +
  o.products.map(id => { const p = App.product(id); return '<div class="prod-row" style="padding:10px 14px"><div class="ph" data-ph="' + p.ph + '" style="width:60px;height:60px;flex:0 0 60px;background:' + DB.PH[p.ph].bg + '"></div><div class="info"><div class="b small ellipsis">' + p.name + '</div><div class="tiny muted">' + p.source + '</div><div class="between"><span class="price sm"><span class="cur">¥</span><span class="num">' + p.price + '</span></span><span class="small muted">×1</span></div></div></div>'; }).join('') +
  '<div class="card-pad"><div class="amount-rows"><div class="arow"><span>订单编号</span><span class="v">' + o.no + '</span></div><div class="arow"><span>下单时间</span><span class="v">' + o.time + '</span></div><div class="arow total"><span>实付金额</span><span class="v">¥' + o.total + '</span></div></div></div></div></div>' +
  '<div class="pad" style="padding-top:0"><div class="card card-pad"><div class="between"><div class="b">本单分账明细</div><span class="tag green">已实时拆分</span></div><div style="margin-top:8px">' + App.splitRows(App.split(o.total, o.type === '同城快送' ? 'merchant' : 'chain')) + '</div><div class="tiny muted" style="margin-top:8px">比例为会议举例值，仅用于原型演示</div></div></div>' +
  '<div class="pad"><div class="btn-row"><button class="btn line" data-toast="已联系在线客服（原型演示）">联系客服</button><a class="btn" href="category.html">再次购买</a></div></div>';
App.refresh();
''')

# ---------------------------------------------------------------- 地址管理
page('address.html', '收货地址', r'''
<div class="pad" style="padding-bottom:0"><div class="notice info"><i data-icon="info"></i><span>收货地址决定可用配送方式：异地地址自动屏蔽同城快送与到店自提，仅保留快递邮寄；支持为异地亲友代买。</span></div></div>
<div id="addrList" style="padding:10px 16px"></div>
''', {'back': True}, r'''
const selectMode = App.q('select') === '1';
const ret = App.q('return') || 'order-confirm.html';
const backToList = selectMode ? 'address.html?select=1&return=' + encodeURIComponent(ret) : 'address.html';
document.getElementById('addrList').innerHTML = App.addresses().map(a =>
  '<div class="card" style="display:flex;gap:10px;padding:14px;margin-bottom:10px;cursor:pointer" data-addr="' + a.id + '">' +
  '<span class="li-icon"><i data-icon="location"></i></span><span class="grow"><div><span class="b">' + a.name + ' ' + a.phone + '</span>' + (a.def ? '<span class="tag brand" style="margin-left:6px">默认</span>' : '') + '</div><div class="li-sub">' + a.region + ' ' + a.detail + '</div><div class="tag ' + (a.city === '长沙' ? 'green' : 'warn') + '" style="margin-top:6px">' + (a.city === '长沙' ? '同城：可快送 / 自提 / 邮寄' : '异地：仅快递邮寄') + '</div></span>' +
  (selectMode ? '' : '<a class="li-arrow" href="address-edit.html?id=' + a.id + '&amp;return=' + encodeURIComponent(backToList) + '"><i data-icon="edit" data-size="16"></i></a>') + '</div>').join('') +
  '<a class="btn block" href="address-edit.html?return=' + encodeURIComponent(backToList) + '" style="margin-top:6px"><i data-icon="plus"></i> 新增收货地址</a>' +
  (selectMode ? '<div class="notice info" style="margin-top:12px"><i data-icon="info"></i><span>选择地址后将返回「' + (ret.indexOf('order-confirm') >= 0 ? '确认订单' : ret.indexOf('gift-receive') >= 0 ? '收礼页' : ret.indexOf('gift-book-redeem') >= 0 ? '礼品册兑换' : ret) + '」。</span></div>' : '');
document.getElementById('addrList').addEventListener('click', e => {
  if (e.target.closest('a[href^="address-edit"]')) return;
  const a = e.target.closest('[data-addr]'); if (!a) return;
  App.setAddress(a.dataset.addr);
  if (selectMode) location.href = ret;
  else App.toast('已设为默认收货地址');
});
App.refresh();
''')

# ---------------------------------------------------------------- 地址表单
page('address-edit.html', '编辑地址', r'''
<div class="pad"><form class="form" id="addrForm" onsubmit="return false">
  <div class="field"><label>收货人</label><input data-required placeholder="请输入姓名" id="f1"></div>
  <div class="field"><label>手机号</label><input data-required placeholder="11 位手机号" id="f2" inputmode="numeric"></div>
  <div class="field"><label>所在地区</label><input data-required placeholder="省 / 市 / 区" id="f3"></div>
  <div class="field"><label>详细地址</label><textarea data-required placeholder="街道、楼栋、门牌号" id="f4"></textarea></div>
  <div class="field"><label>设为默认</label><span class="grow"></span><span class="switch on" id="f5"></span></div>
</form></div>
<div class="pad"><div class="notice"><i data-icon="info"></i><span>原型假设：「所在地区」用文本输入代替省市区三级联动选择器，正式开发接入微信地址组件。</span></div></div>
<div class="pad"><button class="btn block lg" id="save">保存地址</button></div>
''', {'back': True}, r'''
const id = App.q('id'), F = k => document.getElementById(k);
if (id) {
  const a = App.address(id);
  F('f1').value = a.name; F('f2').value = a.phone; F('f3').value = a.region; F('f4').value = a.detail;
  F('f5').classList.toggle('on', !!a.def);
}
F('save').addEventListener('click', () => {
  if (!App.validate(F('addrForm'))) return;
  const list = App.addresses().slice();
  const def = F('f5').classList.contains('on');
  const item = { id: id || ('ad' + Date.now()), name: F('f1').value, phone: F('f2').value, region: F('f3').value, detail: F('f4').value, city: /长沙/.test(F('f3').value) ? '长沙' : /重庆/.test(F('f3').value) ? '重庆' : '其他', def };
  if (def) list.forEach(x => x.def = false);
  if (id) { const i = list.findIndex(x => x.id === id); list[i] = item; } else list.push(item);
  App.Store.set('addresses', list); App.setAddress(item.id);
  App.toast('地址已保存', 'check');
  setTimeout(() => location.href = App.q('return') || 'address.html', 700);
});
''')

# ---------------------------------------------------------------- 送礼专区
page('gift-zone.html', '送礼专区', r'''
<div class="status-hero" style="background:linear-gradient(135deg,#B9802F,#E0AC55);padding:18px 16px"><div class="t">送礼解决方案</div><div class="d">按预算档位 + 收礼人标签，帮你快点做决定</div></div>
<div class="chips" id="levelChips" style="background:#fff"><span class="chip active" data-value="all">全部档位</span><span class="chip" data-value="100">100元</span><span class="chip" data-value="200">200元</span><span class="chip" data-value="300">300元</span><span class="chip" data-value="400">400元</span><span class="chip" data-value="500">500元</span></div>
<div class="chips" id="tagChips" style="background:#fff;padding-top:0"><span class="chip active" data-value="all">全部人群</span><span class="chip" data-value="送长辈">送长辈</span><span class="chip" data-value="送领导">送领导</span><span class="chip" data-value="女士">女士</span><span class="chip" data-value="男士">男士</span><span class="chip" data-value="朋友">朋友</span></div>
<div class="pad"><div class="card" style="padding:14px"><div class="between"><div><div class="b" id="planTitle">推荐方案</div><div class="small muted" id="planDesc" style="margin-top:4px">已按标签筛选，减少选择犹豫</div></div><span class="tag gold">标签筛选</span></div><button class="btn sm ghost" id="planBtn" style="margin-top:12px"><i data-icon="sparkles"></i> 一键生成送礼方案</button></div></div>
<div class="section-head"><h3>档位内商品</h3><span class="small muted" id="cnt"></span></div>
<div class="prod-grid" id="grid"></div>
<div style="padding:12px 16px 24px"><div class="notice brand"><i data-icon="info"></i><span>商品在上架时标注价格档位与适用人群标签，专区以标签筛选逻辑推荐（会议明确「也不是完全是 AI」）。</span></div></div>
''', {'back': True}, r'''
let lv = App.q('level') || 'all', tg = 'all';
if (lv !== 'all') document.querySelectorAll('#levelChips .chip').forEach(c => c.classList.toggle('active', c.dataset.value === lv));
function render() {
  const list = DB.PRODUCTS.filter(p => (lv === 'all' || String(p.level) === lv) && (tg === 'all' || p.tags.indexOf(tg) >= 0));
  document.getElementById('cnt').textContent = list.length + ' 件';
  document.getElementById('planTitle').textContent = (lv === 'all' ? '全档位' : lv + ' 元档') + ' · ' + (tg === 'all' ? '通用' : tg) + '推荐';
  document.getElementById('planDesc').textContent = list.length ? '为你筛出 ' + list.length + ' 款，首选「' + list[0].name + '」' : '该组合暂无商品，换个标签试试';
  document.getElementById('grid').innerHTML = list.map(p => App.productCard(p)).join('') || '<div class="empty" style="grid-column:1/-1"><div class="t">暂无匹配商品</div></div>';
  App.refresh();
}
document.getElementById('levelChips').addEventListener('chipchange', e => { lv = e.detail.value; render(); });
document.getElementById('tagChips').addEventListener('chipchange', e => { tg = e.detail.value; render(); });
document.getElementById('planBtn').addEventListener('click', () => {
  const list = DB.PRODUCTS.filter(p => (lv === 'all' || String(p.level) === lv) && (tg === 'all' || p.tags.indexOf(tg) >= 0));
  if (!list.length) return App.toast('当前组合暂无商品', 'warn');
  App.sheet('为你生成的送礼方案', '<div class="notice brand" style="margin-bottom:12px"><i data-icon="gift"></i><span>预算 ' + (lv === 'all' ? '不限' : lv + ' 元') + ' · 收礼人 ' + (tg === 'all' ? '通用' : tg) + '</span></div>' +
    '<div class="list-item" style="padding:10px 0"><span class="li-icon"><i data-icon="check"></i></span><span class="grow"><span class="b small">' + list[0].name + '</span><div class="li-sub">¥' + list[0].price + ' · ' + list[0].tags.join(' / ') + '</div></span></div>' +
    (list[1] ? '<div class="list-item" style="padding:10px 0"><span class="li-icon"><i data-icon="check"></i></span><span class="grow"><span class="b small">' + list[1].name + '</span><div class="li-sub">¥' + list[1].price + ' · 备选</div></span></div>' : '') +
    '<a class="btn block lg" style="margin-top:14px" href="gift-send.html?id=' + list[0].id + '">就选它，付款后送朋友</a>');
});
render();
''')

# ---------------------------------------------------------------- 送礼转发
page('gift-send.html', '送礼转发', r'''
<div class="gift-cover"><div class="t">把心意，交给对方自己挑</div><div class="d">不用问地址 · 收礼人可自选 / 可二次转赠</div></div>
<div class="pad" style="padding-top:0"><div class="card card-pad"><div class="between"><span class="b">赠送商品</span><span class="tag brand" id="gTag">已付款</span></div><div class="row" style="gap:10px;margin-top:10px" id="gItem"></div></div></div>
<div class="pad" style="padding-top:0"><div class="card card-pad"><div class="between" style="margin-bottom:8px"><span class="b">购买份数</span><span class="small muted">可一次买多份分别转发</span></div><div class="row" style="gap:12px"><span class="stepper" data-stepper id="qtyBox"><button data-step="-1">−</button><input value="1" readonly data-min="1" data-max="10" id="qty"><button data-step="1">+</button></span><span class="small muted" id="qtyTip">1 份 · 共 ¥128</span></div></div></div>
<div class="pad" style="padding-top:0"><div class="form"><div class="field"><label>称呼</label><input id="fromName" value="王先生" placeholder="对方看到的称呼"></div><div class="field" style="align-items:flex-start"><label style="padding-top:2px">祝福语</label><textarea id="blessing" placeholder="写一句祝福（选填）">一点心意，愿你喜欢</textarea></div></div></div>
<div class="pad" style="padding-top:0"><div class="b small" style="margin-bottom:8px">赠送卡片预览</div><div class="card" style="padding:16px;background:linear-gradient(135deg,#FFF3E9,#FFE7D6)"><div class="tiny" style="color:#B9802F;letter-spacing:2px">GIFT FOR YOU</div><div style="font-size:17px;font-weight:800;margin-top:8px" id="previewName">王先生 送你一份好礼</div><div class="small" style="color:#8A5D3B;margin-top:6px" id="previewText">一点心意，愿你喜欢</div><div class="small" style="margin-top:12px;color:#B9802F">打开后可自己填地址，也可以转赠他人 →</div></div></div>
<div class="pad"><div class="notice"><i data-icon="info"></i><span>原型假设：无实体卡券，全程小程序页面流转；「转发」用模拟微信分享弹层演示，并可直接进入收礼页查看效果。</span></div></div>
''', {'back': True}, r'''
const p = App.product(App.q('id') || 'p1');
document.getElementById('gItem').innerHTML = '<div class="ph" data-ph="' + p.ph + '" style="width:64px;height:64px;flex:0 0 64px;background:' + DB.PH[p.ph].bg + '"></div><div class="grow"><div class="b small">' + p.name + '</div><div class="tiny muted" style="margin-top:3px">' + p.sub + '</div><div class="price sm" style="margin-top:5px"><span class="cur">¥</span><span class="num">' + p.price + '</span></div></div>';
function upd() {
  const n = Number(document.getElementById('qty').value);
  document.getElementById('qtyTip').textContent = n + ' 份 · 共 ¥' + (n * p.price);
  document.getElementById('previewName').textContent = document.getElementById('fromName').value + ' 送你一份好礼';
  document.getElementById('previewText').textContent = document.getElementById('blessing').value || '一份心意，请查收';
}
document.getElementById('qtyBox').addEventListener('change', upd);
['fromName', 'blessing'].forEach(id => document.getElementById(id).addEventListener('input', upd));
document.getElementById('shareBtn').addEventListener('click', () => {
  const n = Number(document.getElementById('qty').value);
  App.Store.set('giftSend', { name: document.getElementById('fromName').value, text: document.getElementById('blessing').value, qty: n, pid: p.id });
  App.sheet('转发给微信好友', '<div class="center"><div class="ph round" data-ph="gift" style="width:62px;height:62px;margin:0 auto 12px"></div><div class="b">已生成 ' + n + ' 份礼物页面</div><div class="small muted" style="margin-top:6px">收礼人打开后自行填写收货地址，无需向你索要地址</div></div>' +
    '<div class="list" style="margin:14px 0"><div class="list-item"><span class="li-icon"><i data-icon="users"></i></span><span class="grow small">发送给微信好友</span><span class="tag green">模拟</span></div><div class="list-item"><span class="li-icon"><i data-icon="share"></i></span><span class="grow small">分享到群聊 / 朋友圈</span><span class="tag green">模拟</span></div></div>' +
    '<a class="btn block lg" href="gift-receive.html?from=send">模拟打开：查看收礼页</a>');
});
upd(); App.refresh();
''', footer='''<div class="footer-bar"><button class="btn line" data-toast="已保存为草稿">稍后再送</button><button class="btn lg" id="shareBtn"><i data-icon="share"></i> 转发给朋友</button></div>''')

# ---------------------------------------------------------------- 收礼页
page('gift-receive.html', '收下礼物', r'''
<div class="gift-cover" style="background:linear-gradient(135deg,#C9462F,#8E2C29)"><div class="t" id="rTitle">你收到一份好礼</div><div class="d" id="rSub">来自 王先生 · 一点心意，愿你喜欢</div></div>
<div class="pad" style="padding-top:0"><div class="card card-pad"><div class="between"><span class="b">礼物内容</span><span class="tag gold">无需询问地址</span></div><div class="row" style="gap:10px;margin-top:10px" id="rItem"></div></div></div>
<div class="pad" style="padding-top:0"><div class="card card-pad"><div class="between"><span class="b">收货地址</span><a class="small" style="color:var(--brand)" href="address.html?select=1&amp;return=gift-receive.html">选择 / 新增</a></div><div class="small muted" style="margin-top:8px" id="rAddr"></div></div></div>
<div id="rDone"></div>
<div class="pad"><div class="notice green"><i data-icon="gift"></i><span>收礼人可二次转赠：不喜欢或自己用不上，可转给家人朋友，由最终收礼人填写地址。</span></div></div>
''', {'back': True}, r'''
const send = App.Store.get('giftSend', { name: '王先生', text: '一点心意，愿你喜欢', qty: 1, pid: 'p1' });
const p = App.product(send.pid);
const addr = App.address();
const done = App.Store.get('giftReceived', false);
const fromSend = App.q('from') === 'send';
document.getElementById('rTitle').textContent = done ? '已收下这份好礼' : '你收到一份好礼';
document.getElementById('rSub').textContent = '来自 ' + send.name + ' · ' + send.text + (fromSend ? ' · 由微信好友转发' : '');
document.getElementById('rItem').innerHTML = '<div class="ph" data-ph="' + p.ph + '" style="width:64px;height:64px;flex:0 0 64px;background:' + DB.PH[p.ph].bg + '"></div><div class="grow"><div class="b small">' + p.name + '</div><div class="tiny muted" style="margin-top:3px">' + p.sub + '</div><div class="tiny muted" style="margin-top:4px">共 ' + send.qty + ' 份 · 快递邮寄 / 同城按地址判定</div></div>';
document.getElementById('rAddr').textContent = addr.name + ' ' + addr.phone + '　' + addr.region + ' ' + addr.detail;
document.getElementById('rDone').innerHTML = done
  ? '<div class="pad" style="padding-top:0"><div class="card card-pad center"><div class="result-icon" style="margin:6px auto 8px"><i data-icon="check" data-size="34"></i></div><div class="b">礼物已收下，订单进入履约配送</div><div class="small muted" style="margin-top:6px">可在「我的订单」查看进度</div><a class="btn sm ghost" style="margin-top:12px" href="orders.html">查看订单</a></div></div>'
  : '<div class="pad" style="padding-top:0"><div class="btn-row"><button class="btn line lg" id="transferBtn">转赠他人</button><button class="btn lg" id="acceptBtn">填地址收下</button></div></div>';
if (!done) {
  document.getElementById('acceptBtn').addEventListener('click', () => {
    App.Store.set('giftReceived', true); App.toast('已收下，订单进入履约', 'check');
    setTimeout(() => location.reload(), 800);
  });
  document.getElementById('transferBtn').addEventListener('click', () => {
    App.sheet('转赠给他人', '<div class="form"><div class="field"><label>对方称呼</label><input id="toName" placeholder="如：李叔叔"></div><div class="field"><label>留言</label><input id="toMsg" placeholder="选填"></div></div><button class="btn block lg" style="margin-top:14px" id="doTransfer">确认转赠</button><div class="small muted center" style="margin-top:10px">转赠后由最终收礼人填写地址</div>');
    document.getElementById('doTransfer').addEventListener('click', () => {
      App.closeSheet(); App.toast('已转赠给 ' + (document.getElementById('toName').value || '好友'), 'check');
    });
  });
}
App.refresh();
''')

# ---------------------------------------------------------------- 礼品卡
page('gift-card.html', '我的礼品卡', r'''
<div class="status-hero" style="background:linear-gradient(135deg,#C0492F,#8C2D29);padding:18px 16px"><div class="t">礼品卡包</div><div class="d">线上电子卡 · 可自用 / 可赠送（规则待需求方确认）</div></div>
<div id="cardList" style="padding-top:12px"></div>
<div class="pad"><div class="notice"><i data-icon="info"></i><span><b>原型假设</b>：文档仅提及线上礼品卡，未展开面额、购买、赠送、核销规则。此处默认面额 100 / 200 / 500 元，有效期 12 个月，余额可多次使用，对应待确认项 #12。</span></div></div>
''', {'back': True}, r'''
function renderCards() {
  const list = App.Store.get('giftCards', DB.GIFT_CARDS);
  document.getElementById('cardList').innerHTML = list.map(c =>
    '<div class="gc-card ' + (c.state === '已用完' ? 'dim' : '') + '"><div class="row between"><div><div class="tiny" style="opacity:.85">乡味直达 · 电子礼品卡</div><div class="face" style="margin-top:6px">¥' + c.face + '</div></div><span class="tag" style="background:rgba(255,255,255,.22);color:#fff">' + c.state + '</span></div>' +
    '<div class="row between" style="margin-top:16px;font-size:12px;opacity:.92"><span>' + c.no + '</span><span>余额 ¥' + c.balance + '</span></div><div class="tiny" style="opacity:.75;margin-top:4px">有效期至 ' + c.expire + '</div></div>').join('') +
    '<div class="pad"><div class="btn-row"><button class="btn line" id="buyCard">购买礼品卡</button><a class="btn" href="gift-send.html?id=p4">赠送给朋友</a></div></div>';
  document.getElementById('buyCard').addEventListener('click', () => {
    App.sheet('购买电子礼品卡', '<div class="small muted" style="margin-bottom:10px">选择面额，付款后即时存入卡包（模拟）</div>' +
      '<div class="radio-group" id="faceGroup">' + [100, 200, 500].map((f, i) => '<label class="radio-line"><span class="radio-dot ' + (i === 0 ? 'on' : '') + '" data-value="' + f + '"></span><span class="grow b">¥' + f + ' 面额</span><span class="small muted">12 个月有效</span></label>').join('') + '</div>' +
      '<button class="btn block lg" style="margin-top:14px" id="doBuy">确认购买</button>');
    let face = 100;
    document.getElementById('faceGroup').addEventListener('radiochange', e => face = Number(e.detail.value));
    document.getElementById('doBuy').addEventListener('click', () => {
      const list = App.Store.get('giftCards', DB.GIFT_CARDS).slice();
      list.unshift({ id: 'gc' + Date.now(), face, balance: face, no: 'GC 2026 1202 ' + String(list.length + 1).padStart(4, '0'), expire: '2027-12-02', state: '可使用' });
      App.Store.set('giftCards', list); App.closeSheet(); App.toast('¥' + face + ' 礼品卡已存入卡包', 'check');
      renderCards(); App.refresh();
    });
  });
  App.refresh();
}
renderCards();
''')

# ---------------------------------------------------------------- 礼品册（扫码刮码）
page('gift-book.html', '礼品册兑换', r'''
<div class="book-card" style="margin-top:12px"><div class="top"><div class="ph" data-ph="book" style="height:100%"></div></div><div class="card-pad"><div class="between"><div class="b" style="font-size:16px">乡味直达 · 200 元档礼品册</div><span class="tag gold">线下实体册</span></div><div class="small muted" style="margin-top:6px;line-height:1.8">预印刷统一商品图、二维码与刮刮密码；购买方付款后由后台激活，同档位 20—30 款商品任选一款。</div></div></div>
<div class="pad"><div class="card card-pad"><div class="b">第 1 步 · 扫码进入</div><div class="small muted" style="margin:6px 0 12px">扫描册内二维码（原型用按钮模拟）</div><button class="btn block" id="scanBtn"><i data-icon="scan"></i> 模拟扫码</button>
<div id="scanResult" style="display:none;margin-top:14px"><div class="notice green" style="margin-bottom:4px"><i data-icon="check"></i><span>扫码成功，册号 HB-200-0271，状态：已激活</span></div>
<div class="b" style="margin-top:12px">第 2 步 · 刮开密码并录入</div><div class="scratch"><div class="code"></div><div class="cover">点击刮开涂层</div></div>
<div class="field" style="border:1px solid var(--line);border-radius:9px"><input id="codeInput" placeholder="录入刮出的密码，如 HB-2026-8888"></div><button class="btn block lg" style="margin-top:12px" id="verifyBtn">校验并进入选礼</button></div></div></div>
<div class="pad" style="padding-top:0"><div class="notice warn"><i data-icon="warn"></i><span>未激活的册子仅作样品 / 宣传展示，无法兑换。<button class="btn sm line" style="margin-top:8px" data-toast="该册尚未激活，请联系购买方">查看未激活示例</button></span></div></div>
<div class="pad" style="padding-top:0"><div class="small muted">典型场景：会议回礼、祝寿回礼；轻便易携带，收礼人自选避免送错，适合公开场合。</div></div>
''', {'back': True}, r'''
document.querySelector('.scratch .code').textContent = DB.BOOK_CODE;
document.getElementById('scanBtn').addEventListener('click', () => {
  document.getElementById('scanResult').style.display = 'block';
  App.toast('扫码成功（模拟）', 'check');
});
document.getElementById('verifyBtn').addEventListener('click', () => {
  const v = document.getElementById('codeInput').value.trim().toUpperCase();
  if (!v) return App.toast('请先刮开并录入密码', 'warn');
  if (v !== DB.BOOK_CODE) return App.toast('密码校验失败，请核对后重试', 'warn');
  App.toast('校验通过，进入 200 元档商品池', 'check');
  setTimeout(() => location.href = 'gift-book-redeem.html?level=200', 700);
});
''')

# ---------------------------------------------------------------- 礼品册兑换
page('gift-book-redeem.html', '自选兑换', r'''
<div class="status-hero" style="background:linear-gradient(135deg,#B9802F,#DDB05C);padding:18px 16px"><div class="t" id="bkTitle">200 元档 · 任选一款</div><div class="d" id="bkDesc">册内共 20—30 款同价值商品，原型展示 12 款</div></div>
<div class="pad"><div class="notice brand"><i data-icon="info"></i><span>兑换流程：扫码 → 刮码 → 档位内自选 → 填写收货地址 → 履约配送。也可转赠家人。</span></div></div>
<div class="section-head" style="padding-top:2px"><h3>选择兑换商品</h3><span class="small muted" id="selTip">未选择</span></div>
<div class="prod-grid" id="pool"></div>
<div class="pad"><div class="card card-pad"><div class="between"><span class="b">收货地址</span><a class="small" style="color:var(--brand)" href="address.html?select=1&amp;return=gift-book-redeem.html">更换</a></div><div class="small muted" style="margin-top:8px" id="bkAddr"></div></div></div>
''', {'back': True}, r'''
let sel = '';
const level = Number(App.q('level') || 200);
const lvList = DB.PRODUCTS.filter(p => p.level === level);
let list = lvList.length >= 6 ? lvList : DB.BOOK_POOL.map(id => App.product(id));
list = Array.from(new Map(list.map(p => [p.id, p])).values()).slice(0, 12);
document.getElementById('bkTitle').textContent = level + ' 元档 · 任选一款';
document.getElementById('bkDesc').textContent = '册内共 20—30 款同价值商品，原型展示 ' + list.length + ' 款';
document.getElementById('pool').innerHTML = list.map(p =>
  '<div style="position:relative"><a class="prod-card" href="product.html?id=' + p.id + '">' + App.phHtml(p.ph, 'square') +
  '<div class="info"><div class="name">' + p.name + '</div><div class="meta"><span class="price sm"><span class="cur">¥</span><span class="num">' + p.price + '</span></span></div></div></a>' +
  '<div class="radio-dot" data-pick="' + p.id + '" style="position:absolute;top:8px;right:8px;background:rgba(255,255,255,.9);z-index:2"></div></div>').join('');
const addr = App.address();
document.getElementById('bkAddr').textContent = addr.name + ' ' + addr.phone + '　' + addr.region + ' ' + addr.detail;
document.getElementById('pool').addEventListener('click', e => {
  const d = e.target.closest('[data-pick]'); if (!d) return;
  e.preventDefault(); e.stopPropagation();
  document.querySelectorAll('#pool .radio-dot').forEach(x => x.classList.remove('on'));
  d.classList.add('on'); sel = d.dataset.pick;
  document.getElementById('selTip').textContent = '已选：' + App.product(sel).name;
});
document.getElementById('redeemBtn').addEventListener('click', () => {
  if (!sel) return App.toast('请先在档位内选择一款商品', 'warn');
  App.sheet('兑换成功', '<div class="center"><div class="result-icon" style="margin:4px auto 10px"><i data-icon="check" data-size="34"></i></div><div class="b">' + App.product(sel).name + '</div><div class="small muted" style="margin-top:6px">礼品册已核销，订单进入履约配送</div></div><a class="btn block lg" style="margin-top:16px" href="orders.html">查看订单</a>');
});
App.refresh();
''', footer='''<div class="footer-bar"><button class="btn line" data-toast="已生成转赠页面（原型演示）" data-toast-icon="share">转赠家人</button><button class="btn lg" id="redeemBtn">确认兑换</button></div>''')

# ---------------------------------------------------------------- 门店详情
page('store.html', '门店详情', r'''
<div id="storeTop"></div>
<div class="section-head" style="padding-top:4px"><h3>本店商品</h3><span class="small muted">以同城快送为主</span></div>
<div id="storeGoods"></div>
<div style="padding:12px 16px 24px"><div class="notice"><i data-icon="info"></i><span>入驻商户仅售卖自有合规商品；默认不得调取供应链商品（条件开放取决于第三方分账能力）。产生订单后按约定比例被连锁店抽成，余额归商户。</span></div></div>
''', {'back': True}, r'''
const s = App.store(App.q('id') || 's1');
document.getElementById('storeTop').innerHTML =
  '<div class="store-hero"><div class="ph" data-ph="' + s.ph + '" style="height:100%"></div><div class="overlay"><div style="font-size:20px;font-weight:800">' + s.name + '</div><div class="small" style="margin-top:4px;opacity:.9">★ ' + s.score + ' · ' + s.dist + 'km · ' + s.eta + '达 · 起送 ¥' + s.min + '</div></div></div>' +
  '<div class="pad"><div class="card card-pad"><div class="row" style="gap:8px;flex-wrap:wrap">' + s.tags.map(t => '<span class="tag brand">' + t + '</span>').join('') + '<span class="tag green">商家自送 / 达达快送</span></div><div class="small muted" style="margin-top:10px">📢 ' + s.notice + '</div><div class="divider"></div><div class="row between small"><span class="muted">营业时间</span><span>09:00 — 21:00</span></div><div class="row between small" style="margin-top:6px"><span class="muted">所属连锁店</span><span>' + DB.SETTINGS.chainName + '</span></div></div></div>';
document.getElementById('storeGoods').innerHTML = s.products.map(id => {
  const p = App.product(id);
  return '<div class="prod-row"><div class="ph" data-ph="' + p.ph + '" style="width:92px;height:92px;flex:0 0 92px;background:' + DB.PH[p.ph].bg + '"></div><div class="info"><div><a class="b small" href="product.html?id=' + p.id + '">' + p.name + '</a><div class="tiny muted" style="margin-top:3px">' + p.sub + '</div><div class="tiny muted" style="margin-top:4px">' + p.delivery.join(' / ') + '</div></div><div class="between"><span class="price sm"><span class="cur">¥</span><span class="num">' + p.price + '</span></span><button class="btn sm ghost" data-add="' + p.id + '">加入购物车</button></div></div></div>';
}).join('');
document.getElementById('storeGoods').addEventListener('click', e => {
  const b = e.target.closest('[data-add]'); if (b) App.addCart(b.dataset.add, 1);
});
App.refresh();
''', footer='''<div class="footer-bar"><button class="btn line" data-toast="已为您拨通商家电话（原型演示）" data-toast-icon="phone"><i data-icon="phone"></i> 联系商家</button><a class="btn" href="cart.html"><i data-icon="cart"></i> 去购物车</a></div>''')

# ---------------------------------------------------------------- 生活区详情
page('life-detail.html', '图文详情', r'''
<div id="art"></div>
''', {'back': True}, r'''
const a = App.article(App.q('id') || 'a1');
document.getElementById('art').innerHTML =
  App.phHtml(a.ph, 'wide') +
  '<div class="card" style="margin:10px 16px;border-radius:12px"><div class="card-pad"><div style="font-size:19px;font-weight:800;line-height:1.5">' + a.title + '</div><div class="row between" style="margin-top:10px"><span class="tag green">' + a.source + '</span><span class="tiny muted">' + a.date + '</span></div></div></div>' +
  '<div class="article-body" style="margin:10px 16px;border-radius:12px">' +
  '<p>' + a.summary + '这一方水土的物产与节令，总是紧紧贴在一起：什么时候上山、什么时候下窖、什么时候把第一筐货挑到集上，老辈人心里都有一本账。</p>' +
  '<h3>一、从产地到餐桌</h3><p>各区县的土特产先统一归集至供应链，由本区县连锁店提调上架。首页只放连锁店自主筛选的精品，分类页则是全量商品；想快一点拿到手，就去「附近快送」找身边的入驻门店。</p>' +
  '<div class="ph wide" data-ph="' + a.ph + '" style="margin:6px 0 18px"></div>' +
  '<h3>二、把本地的故事讲给外来的人</h3><p>生活区由平台与当地连锁店官方发布，可对接文旅部门免费接入宣传内容。出差或旅游途中翻一翻，知道这里有什么可看、可吃、可带走。</p>' +
  '<p class="small muted">本栏目为纯图文展示，不开放用户发帖与评论，也不承载交易功能。</p></div>' +
  '<div class="pad"><a class="btn block line" href="life.html">返回生活区</a></div>';
App.refresh();
''')

# ---------------------------------------------------------------- 商户入驻申请
page('merchant-join.html', '商户入驻申请', r'''
<div class="pad"><div class="notice brand"><i data-icon="store"></i><span>入驻商户由所属区县连锁店在本地招募，入驻至「附近快送」板块。平台定品类准入，连锁店有权拒绝不符合定位的申请（你的地盘你做主）。</span></div></div>
<div class="pad" style="padding-top:0"><div class="card card-pad"><div class="b">准入要求</div><div class="small muted" style="margin-top:6px;line-height:1.9">✓ 食品 / 土特产类目（白酒、蛋糕等可入驻；衣服鞋帽、餐饮堂食不引入）<br>✓ 必须具备同城快送履约能力（商家自送或第三方配送）<br>✓ 仅售卖自有合规商品，售卖供应链商品为条件开放</div></div></div>
<div class="pad" style="padding-top:0"><form class="form" id="joinForm" onsubmit="return false">
  <div class="field"><label>门店名称</label><input data-required id="j1" placeholder="如：老街糕点房"></div>
  <div class="field"><label>经营品类</label><select data-required id="j2"><option value="">请选择</option><option>地方风味 / 腊味</option><option>茶饮养生</option><option>糕点零食</option><option>酒水礼盒</option><option>粮油干货</option></select></div>
  <div class="field"><label>联系人</label><input data-required id="j3" placeholder="姓名"></div>
  <div class="field"><label>联系电话</label><input data-required id="j4" inputmode="numeric" placeholder="手机号"></div>
  <div class="field"><label>所在区县</label><input data-required id="j5" value="长沙市岳麓区"></div>
  <div class="field"><label>支持快送</label><span class="grow"></span><span class="switch on" id="j6"></span></div>
  <div class="field" style="align-items:flex-start"><label style="padding-top:2px">资质材料</label><div class="uploader"><i data-icon="camera"></i><span>营业执照</span></div><span class="small muted" style="margin-left:10px;align-self:center">点击上传（原型占位）</span></div>
  <div class="field" style="align-items:flex-start"><label style="padding-top:2px">补充说明</label><textarea id="j7" placeholder="选填：主营商品、配送范围"></textarea></div>
</form></div>
<div class="pad"><button class="btn block lg" id="joinBtn">提交入驻申请</button></div>
''', {'back': True}, r'''
document.querySelector('.uploader').addEventListener('click', () => App.toast('原型演示：此处调起微信相册 / 拍照', 'camera'));
document.getElementById('joinBtn').addEventListener('click', () => {
  if (!App.validate(document.getElementById('joinForm'))) return;
  if (!document.getElementById('j6').classList.contains('on')) return App.toast('入驻附近快送必须具备同城快送能力', 'warn');
  App.sheet('申请已提交', '<div class="center"><div class="result-icon" style="margin:4px auto 10px"><i data-icon="check" data-size="34"></i></div><div class="b">已提交至 ' + DB.SETTINGS.chainName + ' 审核</div><div class="small muted" style="margin-top:6px">连锁店审核通过后可上架自有商品</div></div>' +
    '<div class="steps" style="margin:16px 0"><div class="step done"><div class="circle">1</div>提交申请</div><div class="step"><div class="circle">2</div>连锁店审核</div><div class="step"><div class="circle">3</div>上架商品</div><div class="step"><div class="circle">4</div>订单分账</div></div>' +
    '<a class="btn block lg" href="nearby.html">返回附近快送</a>');
});
''')

# ---------------------------------------------------------------- 定位 / 演示切换
page('location.html', '定位与区县', r'''
<div class="pad"><div class="notice info"><i data-icon="location"></i><span>文档规则：按实时定位的<b>距离</b>自动匹配唯一区县连锁店（不是行政区划归属，也不是附近店铺列表任选）。此页为原型演示开关，可切换三种场景查看不同页面表现。</span></div></div>
<div class="section-head"><h3>当前定位</h3></div>
<div class="pad" style="padding-top:0"><div class="card card-pad" id="curRegion"></div></div>
<div class="section-head" style="padding-top:2px"><h3>切换演示区域</h3><span class="small muted">点击即生效</span></div>
<div class="pad" style="padding-top:0"><div id="regionList"></div></div>
<div class="pad"><div class="card card-pad"><div class="b small">场景对照</div><div class="small muted" style="margin-top:8px;line-height:1.9">已覆盖 → 首页展示该连锁店精品，附近快送展示入驻门店<br>招商中 → 附近快送展示「某县正在招商」，不跳总平台商品页<br>异地代买 → 在收货地址选重庆地址，确认订单只剩快递邮寄</div></div></div>
''', {'back': True}, r'''
function render() {
  const cur = App.region();
  document.getElementById('curRegion').innerHTML = '<div class="row" style="gap:10px"><span class="li-icon"><i data-icon="location"></i></span><div class="grow"><div class="b">' + cur.name + '</div><div class="li-sub">' + cur.store + ' · ' + cur.desc + '</div></div><span class="tag ' + (cur.id === 'covered' ? 'green' : 'warn') + '">' + cur.state + '</span></div>';
  document.getElementById('regionList').innerHTML = DB.REGIONS.map(r =>
    '<div class="card" style="padding:14px;margin-bottom:10px;cursor:pointer" data-region="' + r.id + '"><div class="between"><span class="b">' + r.name + '</span><span class="tag ' + (r.id === cur.id ? 'brand' : 'gray') + '">' + (r.id === cur.id ? '当前' : r.state) + '</span></div><div class="small muted" style="margin-top:5px">' + r.desc + '</div><div class="tiny" style="color:var(--brand);margin-top:8px">点击切换 →</div></div>').join('');
  App.refresh();
}
document.getElementById('regionList').addEventListener('click', e => {
  const d = e.target.closest('[data-region]'); if (!d) return;
  App.setRegion(d.dataset.region); App.toast('已切换定位：' + App.region().name, 'check');
  render();
  setTimeout(() => location.href = d.dataset.region === 'uncovered' ? 'nearby.html' : 'home.html', 800);
});
render();
''')

# ---------------------------------------------------------------- 招商页
page('investment.html', '区县连锁店招商', r'''
<div class="invest-hero"><div class="ph round" data-ph="town"></div><div class="t">浏阳市正在招商</div><div class="d" style="margin-top:8px;font-size:12px;opacity:.9">每区县仅设 1 家连锁店 · 区域独家运营权</div></div>
<div class="pad"><div class="card card-pad"><div class="b">为什么是区域独家</div><div class="small muted" style="margin-top:8px;line-height:1.9">总平台不卖货、不经手交易资金；供应链统一归集商品，由连锁店提调销售。连锁店独立经营、独立核算、自主设计区域页面、自主上下架，并招募本地商户入驻附近快送。</div></div></div>
<div class="pad" style="padding-top:0"><div class="card card-pad"><div class="b">收益构成</div><div class="amount-rows" style="margin-top:8px"><div class="arow"><span>自有商品销售利润</span><span class="v">全额留存</span></div><div class="arow"><span>供应链商品销售利润</span><span class="v">全额留存</span></div><div class="arow"><span>入驻商户订单抽成</span><span class="v">示意 10%</span></div><div class="arow total"><span>总平台抽成</span><span class="v">示意 1%—2%</span></div></div><div class="tiny muted" style="margin-top:8px">比例均为会议举例值，正式比例待双方确认。</div></div></div>
<div class="pad" style="padding-top:0"><div class="card card-pad"><div class="b">招商意向登记</div><form class="form" id="invForm" onsubmit="return false" style="margin-top:10px"><div class="field"><label>姓名</label><input data-required id="i1" placeholder="联系人姓名"></div><div class="field"><label>电话</label><input data-required id="i2" placeholder="手机号"></div><div class="field"><label>意向区县</label><input data-required id="i3" value="浏阳市"></div></form><button class="btn block" id="invBtn" style="margin-top:12px">提交意向</button></div></div>
<div class="pad" style="padding-top:0"><a class="btn block line" href="merchant-join.html">我是本地商户，申请入驻 →</a></div>
''', {'back': True}, r'''
document.getElementById('invBtn').addEventListener('click', () => {
  if (!App.validate(document.getElementById('invForm'))) return;
  App.toast('招商意向已登记（原型演示）', 'check');
});
''')

# --- BUILD ---
def build():
    import json
    made = []
    for p in PAGES:
        opts = p['opts']
        back = '' if opts.get('back') is False else '<a class="nav-back" data-back href="#"><i data-icon="back" data-size="20"></i></a>'
        nav = ('<div class="navbar"><div class="nav-left">' + back + '</div>' +
               '<div class="nav-title">' + p['title'] + '</div>' +
               '<div class="nav-right"><span class="capsule"><span><i data-icon="more" data-size="16"></i></span><span><i data-icon="target" data-size="16"></i></span></span></div></div>')
        cls = (' has-tabbar' if opts.get('tab') else '') + (' has-footer' if p['footer'] else '')
        html = (TMPL.replace('__TITLE__', p['title'])
                    .replace('__STATUS__', STATUS)
                    .replace('__NAV__', nav)
                    .replace('__PAGECLS__', cls)
                    .replace('__BODY__', p['body'].strip('\n'))
                    .replace('__FOOTER__', p['footer'])
                    .replace('__FAB__', p['fab'])
                    .replace('__TABBAR__', TABBAR if opts.get('tab') else '')
                    .replace('__STAGE_NOTE__', STAGE_NOTE)
                    .replace('__OPTS__', json.dumps(opts, ensure_ascii=False))
                    .replace('__JS__', p['js'].strip('\n')))
        path = os.path.join(BASE, p['file'])
        with open(path, 'w', encoding='utf-8') as f:
            f.write(html)
        made.append(p['file'])

    # 内链完整性校验
    known = set(made) | {'index.html'}
    missing = []
    for f in made + (['index.html'] if os.path.exists(os.path.join(BASE, 'index.html')) else []):
        text = open(os.path.join(BASE, f), encoding='utf-8').read()
        for m in re.finditer(r'''(?:href|location\.href\s*=\s*|data-href)\s*=?\s*["']([A-Za-z0-9_-]+\.html[^"']*)["']''', text):
            target = m.group(1).split('?')[0].split('#')[0]
            if target and target not in known:
                missing.append(f + ' -> ' + target)
    print('已生成页面：%d 个（另含 index.html 总览）' % len(made))
    print('页面：' + '、'.join(made))
    if missing:
        print('⚠ 缺失内链：')
        for x in sorted(set(missing)):
            print('   ' + x)
    else:
        print('✓ 所有内链目标文件均存在')

if __name__ == '__main__':
    build()
