// the swell at a buoy in the Caribbean, as last read; the tiles of The Pearl move to it
import {U} from './hall.js';
const DIR=['N','NNE','NE','ENE','E','ESE','SE','SSE','S','SSW','SW','WSW','W','WNW','NW','NNW'];
export const sea={ft:4.9,sec:8.3,from:'E'};
const num=(x,a,b,d)=>{ const n=parseFloat(x); return n>=a&&n<=b?n:d; };
let read=false; function take(d){ const s=d&&d.sea; if(!s) return; read=!isNaN(parseFloat(s.ft))&&!isNaN(parseFloat(s.sec)); sea.ft=num(s.ft,.1,60,sea.ft); sea.sec=num(s.sec,2,30,sea.sec); if(DIR.includes(s.from)) sea.from=s.from; set(); }
function set(){ U.uSea.value.set(sea.ft*.3048,sea.sec,-DIR.indexOf(sea.from)*Math.PI/8,1); }
set(); take(window.__INITIAL_DATA__); try{ window.tiffin?.live?.(take); }catch{}
export const swell=()=>read&&`Here they follow the last reading of a buoy in the Yucatan Basin: ${sea.ft} ft swell every ${sea.sec} sec`;
