/* 连锁同城配送小程序原型 - 统一模拟数据
   所有文案为原型演示数据，非需求文档最终约定。 */
window.DB = (function () {
  const PH = {
    meat:    { bg: 'linear-gradient(135deg,#C8643C,#7A2E1B)', emoji: '🥓', label: '腊味' },
    duck:    { bg: 'linear-gradient(135deg,#D8894A,#8C421C)', emoji: '🦆', label: '酱板鸭' },
    tea:     { bg: 'linear-gradient(135deg,#7E9C63,#33543A)', emoji: '🍵', label: '茶叶' },
    honey:   { bg: 'linear-gradient(135deg,#E9B44C,#A96413)', emoji: '🍯', label: '蜂蜜' },
    lotus:   { bg: 'linear-gradient(135deg,#A8C8A0,#4E7B54)', emoji: '🫘', label: '莲子' },
    cake:    { bg: 'linear-gradient(135deg,#E8B48B,#A65E3C)', emoji: '🥮', label: '糕点' },
    wine:    { bg: 'linear-gradient(135deg,#B5533F,#5A1F1C)', emoji: '🍶', label: '酒水' },
    fish:    { bg: 'linear-gradient(135deg,#8FB7C4,#3C6A7A)', emoji: '🐟', label: '湖鲜' },
    noodle:  { bg: 'linear-gradient(135deg,#E3A255,#9A4522)', emoji: '🍜', label: '面食' },
    wolf:    { bg: 'linear-gradient(135deg,#D2705C,#8C2E26)', emoji: '🫐', label: '枸杞' },
    gift:    { bg: 'linear-gradient(135deg,#E8774A,#A63A2A)', emoji: '🎁', label: '好礼' },
    book:    { bg: 'linear-gradient(135deg,#C9A227,#7A5A12)', emoji: '📖', label: '礼品册' },
    card:    { bg: 'linear-gradient(135deg,#E4633F,#9C2F2A)', emoji: '💳', label: '礼品卡' },
    scenery: { bg: 'linear-gradient(135deg,#6E9BA5,#2E5866)', emoji: '🏞️', label: '文旅' },
    food:    { bg: 'linear-gradient(135deg,#D99A5B,#8A4A25)', emoji: '🍲', label: '美食' },
    store:   { bg: 'linear-gradient(135deg,#E0A96D,#8B5A31)', emoji: '🏪', label: '门店' },
    town:    { bg: 'linear-gradient(135deg,#8FAE8B,#3F6350)', emoji: '🏘️', label: '区县' }
  };

  const CATEGORIES = [
    { id: 'all',    name: '全部分类', icon: 'grid' },
    { id: 'local',  name: '地方风味', icon: 'store' },
    { id: 'tea',    name: '茶饮养生', icon: 'leaf' },
    { id: 'snack',  name: '糕点零食', icon: 'cake' },
    { id: 'wine',   name: '酒水礼盒', icon: 'wine' },
    { id: 'dry',    name: '粮油干货', icon: 'box' },
    { id: 'gift',   name: '送礼专区', icon: 'gift' }
  ];

  const PRODUCTS = [
    { id: 'p1',  name: '湘西农家烟熏腊肉 500g', sub: '古法熏制 · 真空锁鲜', price: 128, old: 158, level: 100, tags: ['送长辈', '男士'], source: '供应链商品', delivery: ['快递'], cat: 'local', ph: 'meat',   sales: 2386 },
    { id: 'p2',  name: '常德酱板鸭 整只装',     sub: '卤香入骨 · 开袋即食', price: 98,  old: 128, level: 100, tags: ['朋友', '男士'], source: '本店自有',   delivery: ['快递', '快送', '自提'], cat: 'local', ph: 'duck',   sales: 1892 },
    { id: 'p3',  name: '君山银针明前茶礼盒',   sub: '一芽一叶 · 双罐礼盒', price: 268, old: 328, level: 300, tags: ['送领导', '送长辈'], source: '供应链商品', delivery: ['快递'], cat: 'tea', ph: 'tea', sales: 976 },
    { id: 'p4',  name: '怀化高山土蜂蜜 500g',  sub: '一年一取 · 波美度42°', price: 168, old: 198, level: 200, tags: ['女士', '送长辈'], source: '供应链商品', delivery: ['快递'], cat: 'tea', ph: 'honey', sales: 1543 },
    { id: 'p5',  name: '湘潭去芯白莲 400g',    sub: '手工通芯 · 粉糯易煮', price: 88,  old: 108, level: 100, tags: ['送长辈'], source: '本店自有', delivery: ['快递', '自提'], cat: 'dry', ph: 'lotus', sales: 1208 },
    { id: 'p6',  name: '北京烤鸭礼盒（跨区）', sub: '供应链调拨 · 一件代发', price: 198, old: 238, level: 200, tags: ['送领导', '朋友'], source: '供应链商品', delivery: ['快递'], cat: 'gift', ph: 'duck', sales: 734 },
    { id: 'p7',  name: '重庆米花糖传统装',     sub: '酥脆不粘牙 · 老字号', price: 68,  old: 88,  level: 100, tags: ['朋友', '女士'], source: '供应链商品', delivery: ['快递'], cat: 'snack', ph: 'cake', sales: 2210 },
    { id: 'p8',  name: '宜宾燃面伴手礼盒',     sub: '6袋装 · 料包齐全', price: 118, old: 148, level: 100, tags: ['朋友'], source: '供应链商品', delivery: ['快递'], cat: 'snack', ph: 'noodle', sales: 865 },
    { id: 'p9',  name: '泸州老窖特曲礼盒',     sub: '52° 500ml×2 礼盒装', price: 398, old: 468, level: 400, tags: ['送长辈', '送领导', '男士'], source: '供应链商品', delivery: ['快递'], cat: 'wine', ph: 'wine', sales: 512 },
    { id: 'p10', name: '安化黑茶茯砖礼盒',     sub: '金花茂盛 · 三年陈', price: 328, old: 398, level: 300, tags: ['送长辈', '送领导'], source: '供应链商品', delivery: ['快递'], cat: 'tea', ph: 'tea', sales: 668 },
    { id: 'p11', name: '邵阳猪血丸子 300g',    sub: '柴火熏香 · 地道宝庆味', price: 78, old: 98, level: 100, tags: ['朋友'], source: '本店自有', delivery: ['快递', '快送', '自提'], cat: 'local', ph: 'meat', sales: 1104 },
    { id: 'p12', name: '洞庭湖银鱼干 250g',    sub: '日晒足干 · 无盐添加', price: 158, old: 188, level: 200, tags: ['送长辈'], source: '供应链商品', delivery: ['快递'], cat: 'dry', ph: 'fish', sales: 903 },
    { id: 'p13', name: '宁夏中宁枸杞礼盒',     sub: '头茬特级 · 免洗即食', price: 138, old: 168, level: 100, tags: ['送长辈', '女士'], source: '供应链商品', delivery: ['快递'], cat: 'tea', ph: 'wolf', sales: 1477 },
    { id: 'p14', name: '老街手工桂花糕',       sub: '当日现做 · 同城快送', price: 46,  old: 58,  level: 100, tags: ['女士', '朋友'], source: '本地商户', delivery: ['快送', '自提'], cat: 'snack', ph: 'cake', sales: 3210 },
    { id: 'p15', name: '城东现炒绿茶 250g',    sub: '当日烘焙 · 门店自提', price: 118, old: 138, level: 100, tags: ['送长辈'], source: '本地商户', delivery: ['快送', '自提', '快递'], cat: 'tea', ph: 'tea', sales: 764 }
  ];

  const TOWERS = [
    { title: '地方风味', desc: '一方水土，一口家乡', items: ['p1', 'p2'] },
    { title: '茶饮养生', desc: '慢下来，喝一杯好茶', items: ['p3', 'p4'] },
    { title: '节庆好礼', desc: '体面，又不用问地址', items: ['p9', 'p10'] }
  ];

  const STORES = [
    { id: 's1', name: '阿婆土菜坊（岳麓店）', ph: 'food', dist: 0.8, score: 4.9, min: 20, eta: '28分钟', tags: ['同城快送', '到店自提'], notice: '本店商品由商家自送，也可选择到店自提', products: ['p11', 'p2', 'p14'] },
    { id: 's2', name: '湘西腊味铺',           ph: 'meat', dist: 1.2, score: 4.8, min: 30, eta: '35分钟', tags: ['同城快送', '快递'], notice: '腊味现切真空包装，支持异地快递', products: ['p1', 'p11'] },
    { id: 's3', name: '城东茶行',             ph: 'tea',  dist: 1.9, score: 4.9, min: 0,  eta: '40分钟', tags: ['同城快送', '到店自提'], notice: '支持到店试饮后自提', products: ['p15', 'p3'] },
    { id: 's4', name: '山货鲜生',             ph: 'honey',dist: 2.4, score: 4.7, min: 25, eta: '45分钟', tags: ['同城快送'], notice: '山货当日达，超时自动赔付优惠券', products: ['p4', 'p12'] },
    { id: 's5', name: '老街糕点房',           ph: 'cake', dist: 3.1, score: 4.8, min: 15, eta: '50分钟', tags: ['同城快送', '到店自提'], notice: '现做糕点，建议提前 1 小时下单', products: ['p14', 'p7'] }
  ];

  const ARTICLES = [
    { id: 'a1', title: '湘西的冬天，从一块腊肉开始', ph: 'meat', date: '2026-11-28', source: '岳麓连锁店 · 官方发布', summary: '立冬之后，火塘上挂起第一排腊肉，是湘西人家默契的仪式。' },
    { id: 'a2', title: '周末去凤凰：一份慢游地图',   ph: 'scenery', date: '2026-11-20', source: '文旅合作 · 官方发布', summary: '沱江两岸的清晨与黄昏，值得留出整整两天。' },
    { id: 'a3', title: '边城茶事：一杯茶里的待客之道', ph: 'tea', date: '2026-11-12', source: '岳麓连锁店 · 官方发布', summary: '客人进门先烧水，茶是本地人最朴素的一句欢迎。' },
    { id: 'a4', title: '赶集日：把秋天装进菜篮子',   ph: 'town', date: '2026-10-30', source: '文旅合作 · 官方发布', summary: '每月逢三逢八，山里的货会集中到镇上。' }
  ];

  const ADDRESSES = [
    { id: 'ad1', name: '王先生', phone: '138****6621', region: '湖南省长沙市岳麓区', detail: '麓谷街道桐梓坡西路 88 号 3 栋 502', city: '长沙', def: true },
    { id: 'ad2', name: '李女士', phone: '159****3078', region: '湖南省长沙市雨花区', detail: '韶山中路 216 号 写字楼 A 座 12F', city: '长沙', def: false },
    { id: 'ad3', name: '王叔叔', phone: '136****9042', region: '重庆市渝中区', detail: '解放碑街道邹容路 68 号 5 单元', city: '重庆', def: false }
  ];

  const ORDERS = [
    { id: 'o1', no: 'CD202612020001', status: '待收货', type: '快递邮寄', products: ['p1', 'p7'], total: 196, time: '2026-12-01 10:24', from: '长沙岳麓连锁店', express: '顺丰速运 SF1392847562' },
    { id: 'o2', no: 'CD202612010007', status: '配送中', type: '同城快送', products: ['p14', 'p11'], total: 124, time: '2026-12-02 09:12', from: '阿婆土菜坊（岳麓店）', express: '商家自送 · 骑手 陈师傅' },
    { id: 'o3', no: 'CD202611280003', status: '已完成', type: '到店自提', products: ['p2'], total: 98, time: '2026-11-28 16:40', from: '阿婆土菜坊（岳麓店）', express: '自提码 8821' },
    { id: 'o4', no: 'CD202611250009', status: '待付款', type: '快递邮寄', products: ['p3'], total: 268, time: '2026-11-25 20:05', from: '长沙岳麓连锁店', express: '' }
  ];

  const GIFT_CARDS = [
    { id: 'gc1', face: 200, balance: 200, no: 'GC 2026 1202 0088', expire: '2027-12-02', state: '可使用' },
    { id: 'gc2', face: 500, balance: 320, no: 'GC 2026 1101 0031', expire: '2027-11-01', state: '可使用' },
    { id: 'gc3', face: 100, balance: 0,   no: 'GC 2026 0908 0117', expire: '2026-09-08', state: '已用完' }
  ];

  // 礼品册 200 元档商品池（原型示意 12 款，文档口径为 20—30 款）
  const BOOK_POOL = ['p4', 'p6', 'p12', 'p13', 'p3', 'p10', 'p9', 'p2', 'p8', 'p5', 'p7', 'p15'];
  const BOOK_CODE = 'HB-2026-8888';

  const REGIONS = [
    { id: 'covered',   name: '长沙市岳麓区', store: '长沙岳麓连锁店', dist: '1.2km', state: '已覆盖', desc: '按就近原则匹配到本区县连锁店' },
    { id: 'uncovered', name: '浏阳市',       store: '暂未布局连锁店', dist: '--',     state: '招商中', desc: '不跳总部商品页，展示招商提示' },
    { id: 'remote',    name: '重庆市渝中区', store: '收货地址为异地', dist: '--',     state: '异地代买', desc: '演示以收货地址判定配送方式' }
  ];

  const SETTINGS = {
    platform: '乡味直达',            // 文档待定：平台正式名称
    chainName: '长沙岳麓连锁店',      // 示例区县连锁店
    platformRate: 2,                 // 文档举例 1%—2%，原型取 2%
    chainRate: 10,                   // 文档举例 10%
    version: 'V1.0 原型'
  };

  return { PH, CATEGORIES, PRODUCTS, TOWERS, STORES, ARTICLES, ADDRESSES, ORDERS, GIFT_CARDS, BOOK_POOL, BOOK_CODE, REGIONS, SETTINGS };
})();
