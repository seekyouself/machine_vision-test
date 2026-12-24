// The nine districts and the plan of every floor, in metres: [x, y, w, d]. The map screen draws from this, and a room that has no
// picture yet is built as a plain box of this size, its doors where the neighbours touch.
// The floors themselves are data: design/黑水市/平面.json, copied into campaign.js by build.mjs.
import { FLOORS, ISLANDS } from './campaign.js';
export const ZONES = ['公寓', '街区', '购物中心', '电视台', '地铁站', '公园', '水族馆', '市立医院', '病毒实验室'];
export { FLOORS, ISLANDS };
export const AREAS = FLOORS.map((f) => f.name);
export const PLAN = {}; FLOORS.forEach((f, area) => Object.entries(f.rooms).forEach(([id, rect]) => (PLAN[id] = { area, zone: f.zone, rect })));

