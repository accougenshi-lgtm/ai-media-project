"""GPU renderer for a cube-shaped Earth (EP039s). Needs moderngl; runs on the Intel UHD 630 like storm.py.
World: km, y up. The face we walk on is the plane y = 0 (|x|, |z| < A); the cube's centre is (0, -A, 0).
Sea and air follow the real equipotentials of a uniform cube (pipeline/cube_earth.py). Near a face they are
spheres: centre 9,625 km under the face centre, sea-level radius 9,710 km. That fits the exact numbers:
shore 1,282 km from the face centre (slope 7.6 deg), Everest height 65 km inland, 100 km at 606 km inland.
  r = CubeScene(720, 1280); img = r.render(params)   # linear RGB float image
Everything is procedural (our own noise, shading and geometry)."""
import pathlib, numpy as np, moderngl
CACHE = pathlib.Path(__file__).resolve().parent.parent / "output" / "storm_cache"
A = 6371 * (np.pi / 6) ** (1 / 3)        # half edge, same volume as Earth (5,135 km)
SC, SR = 9625.0, 9710.0                  # sea sphere: centre depth below the face centre, sea-level radius
SCALES = (0.004, 0.06, 0.9, 14.0, 220.0) # ground texture tile sizes, km

def noise2d(n=1024):
    CACHE.mkdir(parents=True, exist_ok=True); f = CACHE / f"noise2d{n}_v1.npy"
    if f.exists(): return np.load(f)
    rng = np.random.default_rng(39); k = np.fft.fftfreq(n) * n; K = np.hypot(k[:, None], k[None, :])
    def fbm(lo, hi, p):
        F = np.fft.fft2(rng.normal(0, 1, (n, n))); g = np.where((K >= lo) & (K <= hi), 1 / np.maximum(K, 1) ** p, 0); x = np.fft.ifft2(F * g).real
        x /= x.std(); return np.clip(.5 + x * .18, 0, 1)
    out = (np.stack([fbm(2, 300, 1.7), fbm(20, 400, 1.2), fbm(1, 12, 1.5), fbm(60, 500, .6)], -1) * 255).astype(np.uint8); np.save(f, out); return out

VS = "#version 430\nin vec2 v; out vec2 uv; void main(){uv=v; gl_Position=vec4(v,0,1);}"
FS = """#version 430
in vec2 uv; out vec4 o; uniform sampler2D N; uniform vec2 res; uniform float tanf, time, A, SR, sQ, Gcam, morph, haze, starsI, wave;
uniform mat3 view; uniform vec3 cam, sC, sunD, sunC; uniform vec2 cm[5]; uniform float sc[5]; uniform vec3 cc; uniform vec4 ball; uniform float ballRot;
const vec3 BR=vec3(5.8e-3,13.5e-3,33.1e-3); const float BM=8e-3, HR=8., HM=1.2, SC=9625.;
float n2(vec2 p,int c){ return texture(N,p)[c]; }
float hash(vec3 p){ p=fract(p*vec3(443.897,441.423,437.195)); p+=dot(p,p.yzx+19.19); return fract((p.x+p.y)*p.z); }
// ---- air: Kasten-Young air mass for the light path, from height G (km) with sun zenith cosine mu
float airmass(float mu){ float z=degrees(acos(clamp(mu,-1.,1.))); return z>91.? 1e4 : 1./(max(mu,0.)+.50572*pow(max(96.07995-z,.5),-1.6364)); }
vec3 sunT(float G, float mu){ float m=airmass(mu); return exp(-(BR*HR*exp(-G/HR)+BM*1.1*HM*exp(-G/HM))*m); }
// geopotential height (km above sea level) of a camera-relative point, for the face we stand on
float Gh(vec3 q){ float L=length(q-sC); return Gcam+(dot(q,q)-2.*dot(q,sC))/(L+length(sC)); }   // precise near the camera
vec3 upAt(vec3 q){ return normalize(q-sC); }
// colour of land/sea seen from far away on any face, from an absolute position p on (or near) the cube surface
vec3 faceCol(vec3 p, out float sea, out float cl, out float Gf){
  vec3 d=p-cc; vec3 ad=abs(d); vec3 n; vec2 f;
  if(ad.y>=ad.x&&ad.y>=ad.z){ n=vec3(0,sign(d.y),0); f=d.xz; } else if(ad.x>=ad.z){ n=vec3(sign(d.x),0,0); f=d.zy; } else { n=vec3(0,0,sign(d.z)); f=d.xy; }
  vec3 q=d/max(ad.x,max(ad.y,ad.z))*A;              // radial projection onto the cube (keeps patterns through the morph)
  float G=length(q-(-n*(SC-A)))-SR; Gf=G;          // height above this face's sea
  vec2 tp=f/(2.*A)+vec2(dot(n,vec3(.13,.37,.71)));
  float w=n2(tp*1.3,2), v=n2(tp*5.,0), k=n2(tp*19.,1), m=n2(tp*2.3+.4,2);
  sea=smoothstep(4.,-4.,G+(w-.5)*60.);
  vec3 low=mix(vec3(.10,.22,.07),vec3(.36,.31,.17),smoothstep(.35,.65,v)); vec3 hi=vec3(.46,.44,.42)*(.8+.3*k);
  vec3 land=mix(low,hi,smoothstep(3.,12.,G+(v-.5)*6.)); land=mix(land,vec3(.86,.88,.92),smoothstep(10.,30.,G+(k-.5)*10.)*(1.-smoothstep(50.,120.,G)));
  vec3 bare=mix(vec3(.34,.31,.27),vec3(.20,.19,.19),smoothstep(.3,.7,m))*(.65+.6*v)*(.85+.3*k);
  land=mix(land,bare,smoothstep(60.,180.,G));
  vec3 water=mix(vec3(.015,.06,.13),vec3(.02,.12,.18),smoothstep(-30.,0.,G));
  cl=smoothstep(.56,.72,n2(tp*3.1+time*.002,0)*.7+n2(tp*11.,1)*.3)*smoothstep(40.,0.,G);   // clouds stay where the air pools
  return mix(land,water,sea); }
// detailed ground for the face we walk on (camera-relative hit point q, absolute x/z via cm[]); bump normal in nb
float hgt(vec2 o, float dist){ float h=0.; for(int i=0;i<3;i++){ float l=smoothstep(sc[i]*6.,sc[i]*40.,dist); h+=(n2((cm[i]+o)/sc[i],2)-.5)*sc[i]*.02*(1.-l); } return h; }
vec3 groundCol(vec3 q, float G, float dist, out vec3 nb){
  vec2 o=q.xz; float a[5]; for(int i=0;i<5;i++){ vec2 p=(cm[i]+o)/sc[i]; a[i]=n2(p,i==0?3:(i==1?1:0)); }
  float e=max(.0004,dist*.0015); float h0=hgt(o,dist); nb=normalize(vec3(-(hgt(o+vec2(e,0),dist)-h0)/e,1.,-(hgt(o+vec2(0,e),dist)-h0)/e));
  float lod0=smoothstep(.02,.12,dist), lod1=smoothstep(.3,2.,dist), lod2=smoothstep(4.,25.,dist), lod3=smoothstep(60.,300.,dist);
  float f0=mix(a[0],.5,lod0), f1=mix(a[1],.5,lod1), f2=mix(a[2],.5,lod2), f3=mix(a[3],.5,lod3);
  float v=f0*.2+f1*.25+f2*.25+f3*.18+a[4]*.12;
  vec3 sand=mix(vec3(.66,.57,.42),vec3(.55,.47,.34),f1)*(.85+.3*f0); vec3 wet=sand*.6;
  vec3 grass=mix(vec3(.10,.17,.05),vec3(.27,.26,.12),smoothstep(.38,.64,v))*(.75+.5*f0);
  vec3 tund=mix(vec3(.30,.27,.18),vec3(.22,.21,.17),f2)*(.8+.4*f0);
  vec3 rock=mix(vec3(.34,.32,.30),vec3(.20,.19,.18),smoothstep(.4,.6,f1))*(.7+.6*f0);
  vec3 snow=vec3(.80,.84,.90)*(.88+.2*f0); vec3 ice=vec3(.55,.66,.76)*(.85+.25*f1);
  vec3 bare=mix(vec3(.30,.27,.24),vec3(.15,.14,.14),smoothstep(.35,.65,f2))*(.6+.8*f0);
  float s=smoothstep(.0003,.002,G);   // wet sand right at the water
  vec3 c=mix(wet,sand,s); c=mix(c,grass,smoothstep(.012,.05,G+(v-.5)*.03));
  c=mix(c,tund,smoothstep(1.2,2.6,G+(v-.5)*1.5)); c=mix(c,rock,smoothstep(3.,5.,G+(v-.5)*3.));
  float sn=smoothstep(4.5,7.,G+(v-.5)*4.)*(1.-smoothstep(16.,32.,G+(v-.5)*10.)); float pat=smoothstep(.42,.55,f1*.6+f2*.4);
  c=mix(c,mix(snow,ice,smoothstep(12.,22.,G)*.6),sn*pat); c=mix(c,rock*.9,sn*(1.-pat)*.6);
  c=mix(c,bare,smoothstep(18.,40.,G+(v-.5)*10.)); c=mix(c,vec3(.70,.72,.76),smoothstep(.55,.75,f1*.7+f2*.3)*smoothstep(15.,25.,G)*(1.-smoothstep(50.,80.,G))*.35); return c; }   // frost patches (smooth scales only: no sparkle)
vec3 sky(vec3 rd, vec3 T){ float mu=max(0.,dot(rd,sunD)); vec3 c=sunC*T*(smoothstep(.99995,.99998,mu)*60.);
  vec3 sp=floor(rd*900.); float h=hash(sp); float st=step(.9986,h)*pow(hash(sp+7.1),6.)*3.;
  return c+vec3(st)*starsI*T; }
bool box(vec3 ro, vec3 rd, out float t, out vec3 n){
  vec3 bmin=cc-vec3(A)-ro, bmax=cc+vec3(A)-ro; vec3 iv=1./rd; vec3 t0=bmin*iv, t1=bmax*iv; vec3 tn=min(t0,t1), tf=max(t0,t1);
  t=max(max(tn.x,tn.y),tn.z); float te=min(min(tf.x,tf.y),tf.z); if(te<0.||t>te) return false;
  n = t==tn.x? vec3(-sign(rd.x),0,0) : (t==tn.y? vec3(0,-sign(rd.y),0) : vec3(0,0,-sign(rd.z))); return t>0.; }
float sdf(vec3 p){ vec3 d=p-cc; vec3 q=abs(d)-vec3(A-60.); float b=length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.)-60.; return mix(b,length(d)-6371.,morph); }
vec3 sdn(vec3 p){ vec2 e=vec2(2.,0.); return normalize(vec3(sdf(p+e.xyy)-sdf(p-e.xyy),sdf(p+e.yxy)-sdf(p-e.yxy),sdf(p+e.yyx)-sdf(p-e.yyx))); }
void main(){
  vec2 px=uv*vec2(res.x/res.y,1.)*tanf; vec3 rd=normalize(view*vec3(px,1.)); float j=hash(vec3(gl_FragCoord.xy,time));
  // ---------- surface: ray against the cube (camera-relative), or the slumping SDF
  float t=1e9; vec3 n=vec3(0,1,0); bool hit=false;
  if(morph>0.){ vec3 ro=cam; float s=max(0.,length(ro-cc)-7000.); for(int i=0;i<90;i++){ float d=sdf(ro+rd*s); if(d<.5+s*.0004){hit=true;break;} s+=d; if(s>2e5)break; } if(hit){t=s; n=sdn(ro+rd*s);} }
  else { vec3 nn; float tb; if(box(cam,rd,tb,nn)){ hit=true; t=tb; n=nn; } }
  // sea surface of our face: sphere around sC, only above the face plane (stable quadratic, sQ exact from python)
  float ts=1e9; if(morph<=0.){ float b=dot(-sC,rd); float disc=b*b-sQ; if(disc>0.){ float q=-b-sign(b)*sqrt(disc); float t1=q, t2=sQ/q; float te=sQ>0.? min(t1,t2):max(t1,t2); if(te>0.&&cam.y+te*rd.y>0.) ts=te; } }
  bool water=ts<t; if(water) t=ts;
  float tbl=1e9; if(ball.w>0.){ vec3 oc=-ball.xyz; float bb=dot(oc,rd), cq=dot(oc,oc)-ball.w*ball.w, h=bb*bb-cq; if(h>0.){ float tt=-bb-sqrt(h); if(tt>0.&&tt<t) tbl=tt; } }
  // ---------- air of our face: single scattering, exponential steps
  float tEnd=hit||water? t : 4000.; float t0=0.; vec3 ins=vec3(0), Tr=vec3(1); float mu=dot(rd,sunD);
  float pr=3./(16.*3.14159)*(1.+mu*mu), g=.76, pm=3./(8.*3.14159)*((1.-g*g)*(1.+mu*mu))/((2.+g*g)*pow(1.+g*g-2.*g*mu,1.5));
  float R2=SR+130., c2=sQ-130.*(2.*SR+130.), b0=dot(-sC,rd), d2=b0*b0-c2; if(haze>0.&&d2>0.){
    float sq=sqrt(d2), qq=-b0-sign(b0)*sq, ta=min(qq,c2/qq), tb=max(qq,c2/qq); bool inside=c2<0.; float a0=inside?0.:max(ta,0.), a1=min(tb,tEnd);
    const int S=40;
    for(int i=0;i<S;i++){ if(a1<=a0) break; float u0=float(i)/float(S), u1=(float(i)+1.)/float(S); float span=a1-a0;
      float a=inside? span*(exp2(u0*10.)-1.)/1023. : span*u0, b=inside? span*(exp2(u1*10.)-1.)/1023. : span*u1; float ds=b-a; float s=a0+a+ds*(.3+.4*j);
      vec3 q=rd*s; float G=Gh(q); if(G>220.){ continue; } float dr=exp(-max(G,-1.)/HR), dm=exp(-max(G,-1.)/HM);
      vec3 ext=(BR*dr+BM*1.1*dm); vec3 up=upAt(q); vec3 L=sunT(max(G,0.),dot(up,sunD)); vec3 tr=exp(-ext*ds);
      ins+=Tr*L*(BR*dr*pr+BM*dm*pm)*(1.-tr)/max(ext,vec3(1e-9)); Tr*=tr; }
    ins*=haze*sunC*12.; Tr=mix(vec3(1),Tr,haze); }
  vec3 col;
  if(tbl<1e8){ vec3 q=rd*tbl; vec3 nn=normalize(q-ball.xyz); vec3 L=sunC*sunT(max(Gh(q),0.),dot(upAt(q),sunD)); vec3 up=upAt(q);
    vec3 lp=nn; float c=cos(ballRot), s=sin(ballRot); lp=vec3(lp.x*c-lp.y*s, lp.x*s+lp.y*c, lp.z);
    float seg=fract(atan(lp.z,lp.x)/6.28318*6.+.5); vec3 al=seg<.5? vec3(.75,.06,.05):vec3(.85,.85,.80); if(abs(lp.y)>.92) al=vec3(.9,.9,.85);
    float dif=max(0.,dot(nn,sunD)); float spc=pow(max(0.,dot(reflect(rd,nn),sunD)),60.)*.6; vec3 amb=vec3(.10,.16,.28)*(.5+.5*dot(nn,up))+vec3(.05,.04,.03)*(.5-.5*dot(nn,up));
    col=(al*(L*dif+amb)+L*spc)*Tr+ins; o=vec4(col,1.); return; }
  if(hit||water){
    vec3 q=rd*t, p=cam+q; float G=Gh(q); float dist=t; vec3 L=sunC*sunT(max(G,0.),dot(upAt(q),sunD)); float sk=clamp(exp(-max(G,0.)/HR),0.,1.);
    vec3 amb=vec3(.10,.16,.28)*sk*clamp(dot(upAt(q),sunD)+.3,0.,1.)+vec3(.006);
    float sea, cl, Gf; vec3 far=faceCol(p,sea,cl,Gf);
    if(water){ float dep=cam.y+t*rd.y; vec3 wn=normalize(upAt(q)+wave*vec3(n2((cm[1]+q.xz)/sc[1]+time*.05,0)-.5,0.,n2((cm[1]+q.xz)/sc[1]*1.3-time*.04,1)-.5)*.35*exp(-dist/3.));
      float fr=.02+.98*pow(1.-max(0.,dot(wn,-rd)),5.); vec3 rf=reflect(rd,wn); vec3 skyc=vec3(.20,.35,.60)*sk+vec3(.01);
      vec3 body=mix(vec3(.10,.30,.30),vec3(.01,.05,.11),smoothstep(.0,.006,dep));
      col=body*(L*max(0.,dot(upAt(q),sunD))+amb)*.6+fr*skyc+L*pow(max(0.,dot(rf,sunD)),300.)*4.*fr*8.;
      float foam=smoothstep(.0012,.0,dep+.0006*(n2((cm[0]+q.xz)/sc[0]*.2+time*.12,3)-.5)+.0004*sin(time*1.3+q.x*900.))*exp(-dist/2.); col=mix(col,vec3(.85,.88,.9)*(L*.6+amb),foam*.85);
      col=mix(col,far*(L*.5+amb),smoothstep(300.,1500.,dist)); }
    else if(morph<=0.&&n.y>.5&&dist<1500.){ vec3 nb; vec3 g=groundCol(q,G,dist,nb); float lit=max(0.,dot(nb,sunD)); if(ball.w>0.){ vec3 oc=q-ball.xyz; float bb=dot(oc,sunD); vec3 cp=oc-sunD*bb; float dd=length(cp); if(bb<0.) lit*=mix(.15,1.,smoothstep(ball.w*.85,ball.w*1.15,dd)); } col=g*(L*lit+amb*(.6+.4*nb.y)); col=mix(col,(far*(1.-cl)+cl*vec3(.9))*(L*max(0.,dot(n,sunD))+amb),smoothstep(500.,1500.,dist)); }
    else { float lit=max(0.,dot(n,sunD)); vec3 c=mix(far,vec3(.92),cl*.85); col=c*(sunC*lit*.9+vec3(.012)); float rim=pow(1.-max(0.,dot(n,-rd)),3.); col+=vec3(.25,.45,1.)*rim*.25*sea*lit; col+=vec3(.16,.30,.75)*exp(-max(Gf,0.)/22.)*(.35+.65*rim)*lit*.30*(1.-morph); }
    col=col*Tr+ins; }
  else col=sky(rd,Tr*clamp(1.-dot(ins,vec3(.3,.5,.2))*6.,0.,1.))+ins;
  o=vec4(col,1.); }"""

class CubeScene:
    def __init__(self, w=720, h=1280):
        self.c = moderngl.create_standalone_context(require=430); self.w, self.h = w, h
        a = noise2d(); n = a.shape[0]; self.N = self.c.texture((n, n), 4, a.tobytes()); self.N.repeat_x = self.N.repeat_y = True
        self.N.filter = (moderngl.LINEAR_MIPMAP_LINEAR, moderngl.LINEAR); self.N.build_mipmaps(); self.N.anisotropy = 16.0
        q = self.c.buffer(np.array([-1, -1, 1, -1, -1, 1, 1, 1], np.float32).tobytes()); self.p = self.c.program(VS, FS)
        self.va = self.c.vertex_array(self.p, [(q, "2f", "v")]); self.f = self.c.framebuffer([self.c.texture((w, h), 4, dtype="f4")])
    def render(self, u, tiles=8):
        cam = np.array(u["cam"], np.float64); C = np.array([0, -SC, 0]); o = cam - C
        v = dict(dict(ball=(0, 0, 0, 0), ballRot=0.0, morph=0.0), **u); v.update(res=(self.w, self.h), A=A, SR=SR, cc=(0, -A, 0), sC=C - cam, sQ=float(o @ o - SR * SR), Gcam=float(np.sqrt(o @ o) - SR), sc=SCALES,
                 cm=[(cam[0] % (s * 64), cam[2] % (s * 64)) for s in SCALES])
        W, H = self.f.size; self.f.use(); self.f.clear(); self.N.use(0)
        for k, x in v.items():
            if k in self.p: self.p[k].write(np.asarray(x, np.float32).tobytes())
        for j in range(tiles):   # short draws keep Windows' GPU watchdog happy
            a, b = H * j // tiles, H * (j + 1) // tiles; self.f.scissor = (0, a, W, b - a); self.va.render(moderngl.TRIANGLE_STRIP); self.c.finish()
        self.f.scissor = None; return np.nan_to_num(np.frombuffer(self.f.read(components=4, dtype="f4"), np.float32).reshape(H, W, 4)[::-1, :, :3].copy())

def frame_basis(cam, yaw, pitch, roll=0.0, up=None):
    """Camera basis (rows right, up, forward) around the local 'up' (away from the sea-sphere centre). yaw 0 = +x (inland)."""
    cam = np.asarray(cam, float); U = up if up is not None else (cam - np.array([0, -SC, 0])) / np.linalg.norm(cam - np.array([0, -SC, 0]))
    X = np.array([1.0, 0, 0]); X = X - U * (U @ X); X /= np.linalg.norm(X); Z = np.cross(X, U)   # X: inland along the ground's level, Z: to the side
    y, p, r = np.radians([yaw, pitch, roll]); f = (X * np.cos(y) + Z * np.sin(y)) * np.cos(p) + U * np.sin(p)
    R = np.cross(U, f); R /= np.linalg.norm(R); Up = np.cross(f, R)
    return np.stack([R * np.cos(r) + Up * np.sin(r), -R * np.sin(r) + Up * np.cos(r), f])
