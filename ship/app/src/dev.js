// exterior gate only
import * as THREE from 'three'; import {U,setHour} from './light.js'; import {Stage} from './stage.js';
const q=new URLSearchParams(location.search); const s=new Stage(document.querySelector('canvas')); await s.load(); s.hour(+(q.get('h')??2)); const g=(k,d)=>+(q.get(k)??d); s.pose({yaw:g('yaw',0),pitch:g('pitch',3),dist:g('d',420),tx:g('tx',0),ty:g('ty',26),tz:g('tz',0),fov:g('fov',30)}); if(q.get('fit')) window.P=s.fit(s.p,{l:g('l',.04),r:g('r',.04),t:g('top',.3),b:g('b',.2)}); s.t=g('t',5); s.render(); window.S=s; window.THREE=THREE; document.title='ready';
