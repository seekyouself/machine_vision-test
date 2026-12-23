// The edit: which seconds of which shot go where, the captions, and the dips to black. Times are in seconds.
export const FPS = 30;
export const CUT = [
  ['title', 0.3, 3.9], ['title', 5.6, 11.9, , 'in'],
  ['hall', 0.2, 11.4, '固定机位，坦克式操作', 'in'],
  ['street', 0.4, 6.4, '一夜之间，整座城没了声音', 'in'],
  ['diner', 0.0, 8.4, '翻遍每个房间，找到下一把钥匙', 'in'],
  ['menu', 0.7, 4.7], ['menu', 5.4, 8.6],
  ['door', 0.6, 7.2, '开了一扇门，还有下一扇', 'in'],
  ['grab', 0.2, 8.6, '子弹有限，打还是逃？', 'in'],
  ['dogs', 0.1, 2.9], ['train', 0.3, 4.0],
  ['code', 0.5, 4.4, '线索写在文件里，密码自己找', 'in'],
  ['w_avenue', 0.8, 2.6, '三十六个房间，九十七个机位', 'in'], ['w_hospital', 1.0, 2.8], ['w_records', 1.3, 3.1], ['w_lab', 0.8, 2.6], ['w_garage', 0.9, 2.7], ['w_tunnel', 0.9, 2.9], ['w_sewer', 1.0, 2.8], ['w_morgue', 1.0, 2.8],
  ['matron', 1.2, 6.2, '最难缠的，还在下面等着', 'in'], ['leech', 0.7, 6.0], ['tyrant', 2.6, 9.6],
  ['end', 0.2, 5.6, , 'in'],
];
export const LINES = [['end', 1.4, '用电脑浏览器打开，就能试玩']];
let at = 0; export const PLAN = CUT.map(([clip, a, b, cap, dip]) => { const q = { clip, a, b, cap, dip, at, n: Math.round((b - a) * FPS) }; at += q.n / FPS; return q; }); export const TOTAL = at;
