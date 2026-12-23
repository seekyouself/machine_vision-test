// The nine districts and the plan of every floor, in metres: [x, y, w, d]. The map screen draws from this, and a room that has no
// picture yet is built as a plain box of this size, its doors where the neighbours touch.
export const ZONES = ['公寓', '街区', '购物中心', '电视台', '地铁站', '公园', '水族馆', '市立医院', '病毒实验室'];
/** Mall plans were measured on the drawing; these turn its pixels into metres. */
const M = (x0, y0, x1, y1) => [(x0 - 140) / 12.6, (y0 - 678) / 10.4, (x1 - x0) / 12.6, (y1 - y0) / 10.4].map((v) => +v.toFixed(2));
export const FLOORS = [
  { zone: 0, name: '公寓', rooms: { apt304: [0, 0, 8, 6], astair: [8, 0, 6, 6], flat: [14, 0, 7, 6], a_win: [8, -2.8, 12, 2.8], hall: [0, 6, 14, 4], office: [0, 10, 6, 5], storage: [7, 10, 7, 6] } },
  { zone: 1, name: '街区', rooms: { alley: [3, 0, 5, 20], kitchen: [8, 0, 8, 6], diner: [8, 6, 10, 7], street: [8, 13, 22, 15], drug: [0, 20, 8, 6], hotel: [30, 13, 11, 9], upper: [30, 22, 12, 3], r203a: [30, 25, 6, 5], r206a: [36, 25, 6, 5], tramhill: [14, 28, 10, 14] } },
  { zone: 2, name: '购物中心 一楼', rooms: { m_dept: M(53, 497, 206, 626), m_drug: M(233, 517, 378, 626), m_tool: M(378, 517, 525, 626), m_lift: M(525, 556, 561, 626), m_toy: M(561, 556, 744, 626), m_atriumw: M(140, 626, 505, 730), m_atriume: M(505, 626, 795, 730), m_dock: M(53, 730, 206, 908), m_cctv: M(206, 730, 305, 814), m_clock: M(305, 730, 505, 814), m_book: M(505, 730, 742, 814), m_staff1: M(206, 814, 742, 848) } },
  { zone: 2, name: '购物中心 二楼', rooms: { m_food: M(53, 497, 206, 626), m_cook: M(53, 626, 139, 730), m_dress: M(232, 517, 525, 626), m_music: M(561, 556, 778, 626), m_ring2: M(139, 626, 778, 730), m_photo: M(232, 730, 365, 848), m_dark: M(365, 730, 438, 848), m_wc: M(438, 730, 519, 814), m_staff2: M(519, 730, 778, 814), m_bridge: M(778, 560, 995, 830) } },
  { zone: 2, name: '购物中心 三楼', rooms: { m_arcade: M(53, 497, 140, 732), m_beds: M(233, 517, 525, 626), m_ticket: M(561, 556, 778, 626), m_ring3: M(140, 626, 778, 732), m_cinema: M(778, 560, 995, 790), m_proj: M(778, 790, 900, 870), m_boss: M(53, 732, 206, 908), m_blood: M(233, 732, 438, 848), m_iso: M(438, 732, 545, 814) } },
  { zone: 2, name: '购物中心 地下', rooms: { m_power: M(232, 577, 438, 732), m_tools: M(438, 577, 525, 732), m_press: M(585, 577, 776, 732), m_b1: M(305, 732, 776, 783), m_boil: M(438, 783, 610, 882), m_cold: M(610, 783, 776, 882) } },
  { zone: 3, name: '电视台 一楼', rooms: { whall: [-10, 0, 10, 4], squad: [-12, 4, 12, 8], tv_arch: [-12, 12, 12, 8], police: [0, 0, 18, 14], ehall: [18, 0, 4, 14], tv_stud: [22, 0, 14, 11], tv_ctrl: [26, 11, 10, 6], tv_b1: [18, 14, 8, 8] } },
  { zone: 3, name: '电视台 二楼和塔楼', rooms: { skywalk: [-17, 0, 17, 3.2], pupper: [0, 0, 14, 6], pbreak: [0, 6, 7, 6], clockroom: [14, -8, 6, 5], tv_roof: [14, -20, 12, 12], eupper: [22, 0, 12, 3], chief: [22, 3, 8, 6] } },
  { zone: 4, name: '地铁站', rooms: { tunnel: [0, 0, 15, 4], pump: [0, 4, 8, 6], s_disp: [8, 4, 7, 5], subway: [15, 0, 21, 7], train: [15, 7, 15, 3], s_shaft: [30, 7, 5, 6], underpass: [35, 7, 14, 9] } },
  { zone: 5, name: '公园', rooms: { pk_gate: [0, 6, 10, 8], park: [10, 0, 16, 14], pk_tent: [26, 0, 8, 6], pk_shed: [26, 6, 6, 5], pk_green: [6, 14, 14, 9], quay: [26, 11, 20, 4] } },
  { zone: 6, name: '水族馆', rooms: { q_hall: [0, 0, 16, 12], q_office: [-8, 0, 8, 6], q_shop: [-8, 6, 8, 6], q_touch: [16, 0, 12, 8], q_ctrl: [2, -7, 10, 7], q_lab: [28, 0, 8, 7], sewer: [28, 7, 17, 11], basin: [18, 12, 10, 10], q_tunnel: [0, 12, 18, 3.2], q_tank: [0, 15.2, 15, 12], q_sky: [-16, 18, 16, 3.2] } },
  { zone: 7, name: '医院 一楼', rooms: { atrium: [0, 0, 14, 16], hospital: [14, 0, 13, 12], h_nurse: [27, 0, 6, 6], records: [14, -7, 9, 7], h_xray: [0, 16, 9, 7], hstair: [14, 12, 6, 6] } },
  { zone: 7, name: '医院 二楼', rooms: { ward: [0, 0, 14, 7], h_chem: [14, 0, 11, 8], h_mix: [25, 0, 7, 7], pharm: [25, 7, 7, 6] } },
  { zone: 7, name: '医院 三楼和地下', rooms: { h_iso: [0, 0, 12, 8], theatre: [12, 0, 12, 9], h_dir: [24, 0, 9, 7], morgue: [0, 13, 9, 7], h_cold: [9, 13, 12, 9] } },
  { zone: 8, name: '实验室 上层', rooms: { intake: [0, 0, 8, 18], control: [8, -3, 14, 5], shaft: [8, 2, 17, 17], lounge: [25, 2, 12, 8], voss: [25, 10, 8, 6], l_suit: [8, 19, 9, 7], cold: [17, 19, 16, 8] } },
  { zone: 8, name: '实验室 下层', rooms: { grow: [0, 0, 12, 18], lab: [12, 0, 11, 20], l_waste: [23, 0, 16, 8], testroom: [23, 8, 14, 14], l_rail: [23, 22, 22, 8] } },
];
export const AREAS = FLOORS.map((f) => f.name);
export const PLAN = {}; FLOORS.forEach((f, area) => Object.entries(f.rooms).forEach(([id, rect]) => (PLAN[id] = { area, zone: f.zone, rect })));

/** What stands in the middle of a plain room, [x, z, w, d, h] from its centre: arenas need something to run round. */
export const ISLANDS = {
  m_ring2: [[-12.6, 0, 22.8, 5, 0.95], [12.6, 0, 22.8, 5, 0.95]], m_ring3: [[0, 0, 45, 5, 0.95]], m_atriume: [[2, 0, 6, 3, 0.95]], m_dress: [[-6, 0, 6, 2.4, 1.6], [5, 0, 7, 2.4, 1.6]], m_dept: [[0, -1, 6, 3, 1.4]], m_food: [[0, 0, 5, 4, 0.8]],
  m_beds: [[-6, 0, 7, 3, 0.6], [5, 0, 7, 3, 0.6]], m_cinema: [[0, 2, 8, 8, 0.9]], tv_stud: [[0, -0.4, 4.2, 1.6, 1.0], [-4, 0.6, 1.8, 3.4, 2.4], [4, 0.6, 1.8, 3.4, 2.4]], tv_roof: [[0, 0, 3, 3, 3]], q_hall: [[0, 0, 5, 4, 3]], q_tank: [[0, 0, 9, 6, 0.9]],
  q_sky: [[-3.4, 0, 1.6, 0.8, 0.8], [3.4, 0, 1.6, 0.8, 0.8]], h_chem: [[-2.4, 0, 2.6, 3.4, 1.0], [2.4, 0, 2.6, 3.4, 1.0]], l_rail: [[-4.8, 1.95, 5, 0.8, 1.0], [4.8, 1.95, 5, 0.8, 1.0], [-1.2, -2.0, 3.4, 0.7, 1.0]], pk_green: [[0, 0, 7, 3, 1.1]], q_touch: [[0, 0, 5, 3, 0.8]], h_cold: [[0, 0, 4, 2.4, 1.2]], l_waste: [[-3.4, 0, 3, 3, 3], [3.4, 0, 3, 3, 3]],
};
