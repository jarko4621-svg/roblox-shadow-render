import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
export const PROPS: Props = {};
export const TAKES: Take[] = [
 {name:'street', why:'hook: kid and mom walk, stranger whole in background', keys:[K(0.0,['pos:-1.2,0.85,7.2,2.3'],'FS',115,8,42,{push:1.12})]},
 {name:'door', why:'never open the door', keys:[K(4.78,['pos:-0.2,0.85,7.2,2.1'],'FS',100,7,42,{push:1.12})]},
 {name:'late', why:'my shadow is always late', keys:[K(9.22,['pos:0.2,0.85,7.2,2.0'],'MS',125,8,42,{push:1.1})]},
 {name:'knock', why:'something knocked', keys:[K(14.46,['pos:0.2,0.85,7.2,2.0'],'MS',105,9,42,{push:1.14})]},
 {name:'behind', why:'twist: hero turns back, shadow behind', keys:[K(16.90,['pos:0.0,0.85,7.2,2.2'],'FS',120,8,42,{push:1.08})]},
];
export const KICKS: Kick[]=[{t:16.55,a:0.6,z:0.5}]; export const WHIPS: Whip[]=[]; export const FLASHES: Flash[]=[];
