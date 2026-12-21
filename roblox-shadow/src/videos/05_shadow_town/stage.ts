// 06 fake line: shopkeeper (goldman, only talker) hires a line; it becomes real. 32 shots / 20 s.
import {TOTAL, shotAt, type V3} from '../../engine/core/clock';
import {autoGaze} from '../../engine/core/staging';
import type {PersonP, ActName} from '../../engine/chars/rig';
import type {CarP, MeterP, Things} from '../../engine/kits/downtown/street';
import type {CartP} from '../../engine/kits/grocery/store';
export {TOTAL, shotAt};
export type Stage = {people: PersonP[]; carts: CartP[]; extra: string[]; cars: CarP[]; meters: MeterP[]; things: Things; clock: number; nStoryCars: number};
const SPOT: [number, number][] = [[-1.5,7.2],[-0.5,7.2],[0.5,7.2],[1.5,7.2],[2.5,7.2],[3.5,7.2],[-1.0,6.3],[0.0,6.3],[1.0,6.3],[2.0,6.3],[3.0,6.3],[4.0,6.3]];
const CAST = ['youngman','woman','grandma','youngwoman','man','shopper','shopper2','kid','magee','preacher','rancher','cop'] as const;
const GACT: ActName[] = ['present','point','present','proud','point','present','proud','shrug','slump','shrug','think','point','eureka','present','point','think','eureka','present','point','cheer','present','cheer','point','proud','cheer','present','proud','cheer','proud','eureka','cheer','present'];
const GEXPR = ['proud','smug','proud','grin','smug','proud','grin','tired','sad','tired','worried','surprised','grin','proud','smug','worried','grin','happy','proud','grin','happy','grin','proud','grin','happy','grin','proud','grin','proud','shock','grin','proud'] as const;
const OACT: ActName[] = ['idle','bounce','cross','wave','think','idle','bounce','cheer'];
export function stage(f: number): Stage {
  const s = shotAt(f), i = parseInt(s.name.slice(1), 10), lf = s.lf, P: PersonP[] = [];
  const cars: CarP[] = [{p: [6.75, 0, 9.45], ry: Math.PI, col: '#2f4f6a'}, {p: [-6.75, 0, 9.45], ry: Math.PI, col: '#a8443a'}];
  const n = i < 10 ? 3 : i < 14 ? 5 : i < 18 ? 6 : i < 20 ? 8 : i < 23 ? 10 : 12;
  const gx = i === 31 ? -2.5 : -2.6 + (i % 3) * 0.2;
  P.push({who: 'goldman', p: [gx, 0, 8.4], act: GACT[i], expr: GEXPR[i] as any, talk: true, gaze: 'cam', lf});
  for (let k = 0; k < n; k++) {
    const [x, z] = SPOT[k];
    const excited = i >= 18;
    const act: ActName = excited ? (k % 3 === 0 ? 'cheer' : 'bounce') : i >= 7 && i < 10 ? (k === 0 ? 'tired' : 'cross') : OACT[(k + i) % OACT.length];
    const expr = excited ? 'happy' : i >= 7 && i < 10 ? 'tired' : i >= 10 && i < 14 ? 'surprised' : k % 2 ? 'happy' : 'smug';
    P.push({who: CAST[k], p: [x, 0, z], act, expr: expr as any, lf: lf + k * 3, seed: k * 7 + 1});
  }
  autoGaze(P, []);
  const clock = i < 20 ? 9 + i * 0.1 : 12;
  return {people: P, carts: [], extra: [], cars, meters: [], things: {}, clock, nStoryCars: cars.length};
}
