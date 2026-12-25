/* Zweibeiner auf Zehen (Echsen, Voegel): raeumliche Zwei-Knochen-IK, Knie nach vorn, Fuss rollt ueber den Zehenballen ab */
import*as THREE from'three';
const Q=THREE.Quaternion,V=THREE.Vector3,E=THREE.Euler,PI=Math.PI,cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),sm=x=>{x=cl(x);return x*x*(3-2*x)},lp=(a,b,t)=>a+(b-a)*t;
const bas=(d,n,q)=>{const x=d.clone().normalize(),z=n.clone().normalize(),y=new V().crossVectors(z,x).normalize();z.crossVectors(x,y);return q.setFromRotationMatrix(new THREE.Matrix4().makeBasis(x,y,z))};
/* toe = Zehenballen (rechte Seite) im Modellmass; Bein 0 = rechts, 1 = links */
export function biped(M,toe){const B={};for(const[b,p,q]of M.bones)B[b]=new V(...q);const hr=B.hips,L=['R','L'].map((n,i)=>{const H=B['thigh'+n],K=B['shin'+n],F=B['foot'+n],u=K.clone().sub(H),w=F.clone().sub(K),nn=new V().crossVectors(u,w),T=new V(toe[0],toe[1],toe[2]*(i?-1:1));return{n,h:H.clone().sub(hr),F,T,v:F.clone().sub(T),l1:u.length(),l2:w.length(),q1:bas(u,nn,new Q()).invert(),q2:bas(w,nn,new Q()).invert(),s:i?-1:1}});
 const solve=(p,g,t,fq,out)=>{const d=t.clone().sub(g.h),D=cl(d.length(),Math.abs(g.l1-g.l2)+.02,(g.l1+g.l2)*.992);d.normalize();const pole=new V(1,.15,g.s*(.12+out)),n=new V().crossVectors(pole,d).negate().normalize(),A=Math.acos(cl((g.l1*g.l1+D*D-g.l2*g.l2)/(2*g.l1*D),-1,1)),u=d.clone().applyAxisAngle(n,A);if(u.dot(pole)<d.clone().applyAxisAngle(n,-A).dot(pole))u.copy(d).applyAxisAngle(n,-A);const w=d.clone().multiplyScalar(D).addScaledVector(u,-g.l1),nn=new V().crossVectors(u,w);
  const T=bas(u,nn,new Q()).multiply(g.q1),G=bas(w,nn,new Q()).multiply(g.q2);p['thigh'+g.n]=T;p['shin'+g.n]=T.clone().invert().multiply(G);p['foot'+g.n]=G.clone().invert().multiply(fq)};
 const K={L,B,hr,/* Fuss im Raum: Versatz der Zehen, Abrollwinkel (negativ = Ferse hoch), Drehung nach aussen */
  put(p,i,dx,dy,dz,pit=0,yaw=0,out=0){const g=L[i],e=p.hips||[0,0,0],o=p.pos||[0,0,0],q=new Q().setFromEuler(new E(e[0],e[1],e[2],'YZX')),qi=q.clone().invert(),f=new Q().setFromEuler(new E(0,-yaw*g.s,pit,'YZX')),t=g.v.clone().applyQuaternion(f).add(g.T);t.x+=dx-hr.x-o[0];t.y+=dy-hr.y-o[1];t.z+=dz-hr.z-o[2];t.applyQuaternion(qi);solve(p,g,t,qi.multiply(f),out)},
  /* schlaffes Bein im Koerpersystem */
  limp(p,i,dx,dy,dz,pit=0){const g=L[i],t=g.F.clone().sub(hr);t.x+=dx;t.y+=dy;t.z+=dz*g.s;solve(p,g,t,new Q().setFromEuler(new E(0,0,pit)),.1)},
  /* Laufschritt: ph 0..1, A halbe Schrittweite, st Anteil am Boden, h Hub */
  gait(p,i,ph,A,st,h,z=0,x0=0){const f=((ph%1)+1)%1;let x,y=0,r;if(f<st){const s=f/st;x=lp(A,-A,s);r=-.75*Math.pow(s,3)+.12*(1-s)*(1-s)}else{const s=(f-st)/(1-st);x=lp(-A,A,sm(s));y=h*Math.sin(PI*Math.pow(s,.8));r=lp(-.75,.12,sm(s))-.5*Math.sin(PI*Math.min(1,s*1.25))}K.put(p,i,x+x0,y,z*L[i].s,r)}};return K}
