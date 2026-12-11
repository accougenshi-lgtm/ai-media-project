"""GPU volumetric storm renderer (first-person fall). Needs `pip install moderngl`; runs on the Intel UHD 630.
  r = Storm(720, 1280); hdr, T = r.volume(params)      # linear RGB float image + transmittance to params['boltD'] (for lightning)
  hands = r.hands(params)                               # premultiplied RGBA float, space-suit gloves in view space
World: y up, units ~ 1 km. Everything is procedural (our own noise, shading and geometry)."""
import pathlib, numpy as np, moderngl
CACHE = pathlib.Path(__file__).resolve().parent.parent / "output" / "storm_cache"

def noise_volume(n=128):
    CACHE.mkdir(parents=True, exist_ok=True); f = CACHE / f"noise{n}_v1.npy"
    if f.exists(): return np.load(f)
    rng = np.random.default_rng(11); k = np.fft.fftfreq(n) * n; K = np.sqrt(k[:, None, None] ** 2 + k[None, :, None] ** 2 + k[None, None, :] ** 2)
    def fbm(lo, hi, p):
        F = np.fft.fftn(rng.normal(0, 1, (n, n, n))); g = np.where((K >= lo) & (K <= hi), 1 / np.maximum(K, 1) ** p, 0); x = np.fft.ifftn(F * g).real
        x /= x.std(); return np.clip(.5 + x * .19, 0, 1)
    def worley(c):
        pts = rng.random((c, c, c, 3)); g = (np.arange(n) + .5) / n * c; gx = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).astype(np.float32); ci = gx.astype(int); best = np.full((n, n, n), 9., np.float32)
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                for dz in (-1, 0, 1):
                    q = ci + (dx, dy, dz); d = q + pts[tuple((q % c).reshape(-1, 3).T)].reshape(n, n, n, 3) - gx; best = np.minimum(best, (d ** 2).sum(-1))
        return 1 - np.clip(np.sqrt(best), 0, 1)
    p = fbm(2, 40, 1.9); w1 = worley(6) * .6 + worley(12) * .27 + worley(24) * .13; w2 = worley(8) * .5 + worley(16) * .3 + worley(32) * .2
    base = np.clip(p * .55 + w1 * .62, 0, 1); lo, hi = np.percentile(base, [.5, 99.5]); base = np.clip((base - lo) / (hi - lo), 0, 1)
    out = (np.stack([base, w2, fbm(1, 6, 1.6), fbm(8, 60, 1.0)], -1) * 255).astype(np.uint8); np.save(f, out); return out

VS = "#version 430\nin vec2 v; out vec2 uv; void main(){uv=v; gl_Position=vec4(v,0,1);}"
VOL = """#version 430
in vec2 uv; out vec4 o; uniform sampler3D N; uniform vec2 res; uniform float tanf, time, seed;
uniform vec3 cam; uniform mat3 view;             // columns: right, up, forward
uniform float yS, eyeR, wallW, swirl, spin, wob, scale, topY, topS, dens, haze, boltD, maxD, metal; uniform vec4 deck[3];  // y, thickness, amount
uniform vec3 sunD, sunC, ambT, ambB, skyT, skyB, hazeC, alb, albD; uniform vec4 lp[4]; uniform vec3 lc[4]; uniform float glow; uniform vec3 glowC;
float hash(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233))+seed)*43758.5453);}
vec3 warp(vec3 p, out float r){
  vec2 q=p.xz-wob*vec2(sin(p.y*.047),cos(p.y*.039)); r=length(q); float a=swirl*log(r+1.)+p.y*swirl*.028-time*spin/(1.+.12*r); float c=cos(a),s=sin(a);
  return vec3(c*q.x-s*q.y,p.y*yS,s*q.x+c*q.y)/scale; }
float D(vec3 p, bool hi){
  float r; vec3 s=warp(p,r); float n=textureLod(N,s,0.).r; float lo=textureLod(N,s*.31+.37,0.).r;
  float R=eyeR*(1.+.28*sin(p.y*.09+1.)+.16*sin(p.y*.23)); float wall=smoothstep(-wallW,wallW,r-R+(lo-.5)*eyeR*1.1);
  float top=smoothstep(topY+topS,topY-topS,p.y+(lo-.5)*topS*-2.6); float c=wall*top;
  for(int i=0;i<3;i++){ float z=(p.y-deck[i].x+(lo-.5)*deck[i].y*2.)/deck[i].y; c=max(c,deck[i].z*exp(-z*z)); }
  float d=c*1.12+n*.95-1.08; if(d<=0.) return 0.;
  if(hi){ float w=textureLod(N,s*3.1,0.).g, f=textureLod(N,s*7.,0.).a; d-=(1.-w)*.62*(1.-d*.6)+(f-.5)*.22; }
  return max(d,0.)*dens; }
float G(vec3 p){ float r; vec3 s=warp(p,r); float n=textureLod(N,s*.55,0.).b, m=textureLod(N,s*1.5+n*.35,0.).b; return eyeR*1.05-r+(n-.5)*eyeR*2.2+(m-.5)*eyeR*.8; }
vec3 env(vec3 d){ float b=.5+.5*sin(d.y*6.+d.x*3.5+time*.8), b2=.5+.5*sin(d.z*9.-d.x*5.+1.); return vec3(.012,.011,.014)+vec3(.16,.17,.20)*pow(b2,10.)+vec3(.85,.20,.035)*pow(b,7.)+vec3(2.6,1.35,.55)*pow(b,40.)+glowC*glow*.35*pow(max(0.,-d.y),3.); }
void main(){
  vec2 px=uv*vec2(res.x/res.y,1.)*tanf; vec3 rd=normalize(view*vec3(px,1.)); float j=hash(gl_FragCoord.xy);
  float ry=rd.y; vec3 bg=mix(skyB,skyT,smoothstep(-.25,.5,ry)); float sd=max(0.,dot(rd,sunD)); bg+=sunC*(pow(sd,900.)*9.+pow(sd,16.)*.10); bg+=glowC*glow*pow(max(0.,-ry),3.);
  if(metal>.001){
    float t=.3; bool hit=false; for(int i=0;i<70;i++){ float g=G(cam+rd*t); if(g<.02*t){hit=true;break;} t+=max(.04,g*.38); if(t>maxD)break; }
    vec3 c=bg; if(hit){ vec3 p=cam+rd*t; float e=.04+.006*t; vec3 n=normalize(vec3(G(p+vec3(e,0,0))-G(p-vec3(e,0,0)),G(p+vec3(0,e,0))-G(p-vec3(0,e,0)),G(p+vec3(0,0,e))-G(p-vec3(0,0,e))));
      float fr=pow(1.-max(0.,dot(n,-rd)),3.); vec3 rf=reflect(rd,n); c=env(rf)*(.55+.9*fr); for(int i=0;i<4;i++){ vec3 L=lp[i].xyz-p; float q=dot(L,L); c+=lc[i]*(pow(max(0.,dot(rf,normalize(L))),18.)*3.+.15)/(1.+q*lp[i].w); } }
    float f=1.-exp(-t*haze); c=mix(c,hazeC+glowC*glow*pow(max(0.,-ry),2.),f); o=vec4(c,exp(-t*haze)); if(metal>.999) return; bg=c; }
  vec3 col=vec3(0); float T=1., Tb=1., t=.25, k=1.075; t*=1.+j*(k-1.);
  float g=.55, mu=dot(rd,sunD); float ph=mix((1.-g*g)/pow(1.+g*g-2.*g*mu,1.5),(1.-.09)/pow(1.09+.6*mu,1.5),.4)*.32;
  for(int i=0;i<84;i++){
    vec3 p=cam+rd*t; float dt=t*(k-1.); float d=D(p,t<90.); float ext=d+haze;
    vec3 S=hazeC*haze;
    if(d>.004){
      float tau=D(p+sunD*.9,false)*.9+D(p+sunD*2.6,false)*2.2+D(p+sunD*6.5,false)*4.5;
      float up=D(p+vec3(0,2.2,0),false), powd=1.-.6*exp(-d*3.);
      vec3 a=mix(alb,albD,clamp(d*.9+up*.35,0.,1.));
      vec3 li=sunC*ph*(exp(-tau*.85)+.22*exp(-tau*.22))*powd*1.7+mix(ambB,ambT,exp(-up*1.3));
      li+=glowC*glow*.5*exp(-up*.2)*max(0.,1.-D(p-vec3(0,2.,0),false)*.8);
      S+=d*a*li; }
    for(int q=0;q<4;q++){ vec3 L=lp[q].xyz-p; float l2=dot(L,L); if(l2*lp[q].w<60.){ float sh=d>.004?exp(-D(p+normalize(L)*1.6,false)*1.1):1.; S+=lc[q]*(d*sh+haze*.35)/(1.+l2*lp[q].w); } }
    float tr=exp(-ext*dt); col+=T*S*(1.-tr)/max(ext,1e-5); T*=tr; if(t<boltD) Tb=T;
    if(T<.012||t>maxD) break; t+=dt; }
  o=vec4(col+T*bg,Tb); if(metal>.001&&metal<.999) o=vec4(mix(col+T*bg,bg,metal),Tb);
}"""
HANDS = """#version 430
in vec2 uv; out vec4 o; uniform sampler3D N; uniform vec2 res; uniform float tanf; uniform mat4 arm[2]; uniform vec4 pose[2]; // x: finger curl, y: spread, z: wrist bend
uniform vec3 sunV, sunC, ambT, ambB, upV, flD, flC, glowV, glowC; uniform float frost;
float sm(float a,float b,float k){float h=clamp(.5+.5*(b-a)/k,0.,1.);return mix(b,a,h)-k*h*(1.-h);}
float cap(vec3 p,vec3 a,vec3 b,float r1,float r2){vec3 pa=p-a,ba=b-a;float h=clamp(dot(pa,ba)/dot(ba,ba),0.,1.);return length(pa-ba*h)-mix(r1,r2,h);}
float box(vec3 p,vec3 b,float r){vec3 q=abs(p)-b;return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.)-r;}
int mat;
// glove space: +z = towards fingertips, +y = back of the hand, x across (thumb at +x)
float glove(vec3 p,vec4 ps){
  float rib=.012*sin(p.z*46.); float d=cap(p,vec3(0,0,-.66),vec3(0,-.02,-3.),.31,.46)+rib*smoothstep(-.7,-.9,p.z)*smoothstep(-1.5,-1.3,p.z); mat=0;
  float lr=length(p.xy); float ring=max(abs(lr-.33)-.045,abs(p.z+.60)-.055)-.02; float rin2=max(abs(lr-.35)-.03,abs(p.z+.72)-.02)-.015;
  float hd=box(p-vec3(0,-.01,-.06),vec3(.20,.035,.22),.10); hd=sm(hd,cap(p,vec3(0,0,-.62),vec3(0,0,-.25),.25,.17),.12);
  float tipm=1e3, arm2=1e3, seam=1e3;
  for(int i=0;i<4;i++){ float fi=float(i); float x=(fi-1.5)*-.140; float ln=.215-.022*abs(fi-1.3); float an=(1.5-fi)*ps.y; float c=ps.x*(.8+.14*fi);
    vec3 a=vec3(x,.0,.17-.02*abs(fi-1.3)); vec3 b=a+ln*1.15*normalize(vec3(sin(an),-sin(c*.45),cos(c*.45))); vec3 m=b+ln*.85*normalize(vec3(sin(an),-sin(c*1.1),cos(c*1.1))); vec3 e=m+ln*.62*normalize(vec3(sin(an),-sin(c*1.7),cos(c*1.7)));
    float f=sm(sm(cap(p,a,b,.084,.072),cap(p,b,m,.072,.064),.012),cap(p,m,e,.064,.054),.012); hd=sm(hd,f,.028); tipm=min(tipm,length(p-e)-.11); seam=min(seam,min(abs(length(p-b)-.085),abs(length(p-m)-.075)));
    arm2=min(arm2,sm(length((p-a-vec3(0,.062,-.02))*vec3(1.,1.5,.8))-.066,cap(p,mix(a,b,.35)+vec3(0,.052,0),mix(a,b,.8)+vec3(0,.045,0),.042,.036),.01)); }
  vec3 a=vec3(.17,-.04,-.18), b=a+.27*normalize(vec3(.75,-.10,.60)), e=b+.22*normalize(vec3(.30,-.10-.5*ps.x,.95)); hd=sm(hd,sm(cap(p,a,b,.105,.080),cap(p,b,e,.078,.060),.015),.05); tipm=min(tipm,length(p-e)-.11);
  hd+=.004*smoothstep(.012,.0,seam);
  float pl=box(p-vec3(0,.105+.06*(.04-p.x*p.x),-.08),vec3(.15,.010,.13),.022);
  float str=max(abs(length(p.xy*vec2(1.,1.15))-.235)-.02,abs(p.z+.40)-.035)-.01;
  float r=d; if(hd<r){r=hd; mat=tipm<0.?2:4;} if(pl<r){r=pl;mat=3;} if(arm2<r){r=arm2;mat=3;} if(str<r){r=str;mat=5;} if(ring<r){r=ring;mat=1;} if(rin2<r){r=rin2;mat=5;} return r; }
int mm; float map(vec3 p){ float d=9.; for(int i=0;i<2;i++){ vec3 q=(arm[i]*vec4(p,1)).xyz; float g=length(q-vec3(0,0,-1.1))-2.5; if(g>.4){d=min(d,g);continue;} g=glove(q,pose[i]); if(g<d){d=g;mm=mat;} } return d; }
void main(){
  vec4 acc=vec4(0);
  for(int aa=0;aa<2;aa++){ vec2 jj=(aa==0?vec2(.25,-.25):vec2(-.25,.25))/res*2.; vec3 rd=normalize(vec3((uv+jj)*vec2(res.x/res.y,1.)*tanf,1.)); float t=.25; bool hit=false;
  for(int i=0;i<110;i++){ float d=map(rd*t); if(d<.0025*t){hit=true;break;} t+=d*.50; if(t>6.) break; }
  if(!hit) continue;
  vec3 p=rd*t; float e=.004; vec2 k=vec2(1,-1); vec3 n=normalize(k.xyy*map(p+k.xyy*e)+k.yyx*map(p+k.yyx*e)+k.yxy*map(p+k.yxy*e)+k.xxx*map(p+k.xxx*e)); map(p); int m=mm;
  vec3 tq=p; for(int i=0;i<2;i++){ vec3 q=(arm[i]*vec4(p,1)).xyz; if(i==0||q.z*q.z+dot(q.xy,q.xy)<dot(tq,tq)) tq=q; }
  float fb=textureLod(N,tq*1.7,0.).a-.5, wv=sin(tq.x*190.)*sin(tq.z*190.); vec3 bn=normalize(n+.22*vec3(textureLod(N,tq*1.1,0.).b-.5,textureLod(N,tq*1.1+.3,0.).b-.5,fb)*(m==1?.15:1.));
  vec3 al=vec3(.10,.10,.105); float sp=.12, gl=18.; if(m==0) al=vec3(.17,.17,.165); if(m==1){al=vec3(.34,.05,.03);sp=.6;gl=50.;} if(m==2){al=vec3(.045,.047,.05);sp=.35;gl=30.;} if(m==3){al=vec3(.23,.235,.24);sp=.8;gl=45.;} if(m==4){al=vec3(.085,.085,.09);sp=.10;} if(m==5){al=vec3(.20,.18,.15);sp=.9;gl=70.;}
  al*=1.+.25*fb+.05*wv; if(m==0){ float s=smoothstep(.03,.0,abs(tq.z+1.75)-.09); al=mix(al,vec3(.34,.05,.03),s);} al=mix(al,vec3(.8,.86,.9),frost*smoothstep(.45,.75,textureLod(N,tq*.9+.2,0.).r)*(.4+.6*max(0.,n.y)));
  float ao=clamp(.45+.55*map(p+n*.10)/.10,0.,1.); vec3 v=-rd; vec3 c=al*mix(ambB,ambT,.5+.5*dot(bn,upV))*ao;
  #define LT(L,C) { float q=max(0.,dot(bn,L)); c+=C*(al*(q*.9+.1*pow(1.-max(0.,dot(bn,v)),2.))+sp*pow(max(0.,dot(bn,normalize(L+v))),gl))*ao; c+=C*.35*pow(1.-max(0.,dot(n,v)),4.)*max(0.,.5+.5*dot(n,L)); }
  LT(sunV,sunC) LT(flD,flC) LT(glowV,glowC)
  acc+=vec4(c,1.)*.5; }
  o=acc;
}"""

class Storm:
    def __init__(self, w=720, h=1280, hw=1080, hh=1920):
        self.c = moderngl.create_standalone_context(require=430); self.w, self.h, self.hw, self.hh = w, h, hw, hh
        a = noise_volume(); n = a.shape[0]; self.N = self.c.texture3d((n, n, n), 4, a.tobytes()); self.N.repeat_x = self.N.repeat_y = self.N.repeat_z = True; self.N.filter = (moderngl.LINEAR, moderngl.LINEAR)
        q = self.c.buffer(np.array([-1, -1, 1, -1, -1, 1, 1, 1], np.float32).tobytes()); self.p = self.c.program(VS, VOL); self.q = self.c.program(VS, HANDS)
        self.va = [self.c.vertex_array(x, [(q, "2f", "v")]) for x in (self.p, self.q)]; self.f = [self.c.framebuffer([self.c.texture(s, 4, dtype="f2")]) for s in ((w, h), (hw, hh))]
    def _draw(self, k, prog, u, tiles):
        W, H = self.f[k].size; self.f[k].use(); self.f[k].clear(); self.N.use(0)
        for n, v in dict(u, res=(W, H)).items():
            if n in prog: prog[n].write(np.asarray(v, np.float32).tobytes())
        self.c.enable_only(moderngl.NOTHING)
        for j in range(tiles):      # tiles: keep each draw short so Windows' GPU watchdog and the desktop stay happy
            a, b = H * j // tiles, H * (j + 1) // tiles; self.f[k].scissor = (0, a, W, b - a); self.va[k].render(moderngl.TRIANGLE_STRIP); self.c.finish()
        self.f[k].scissor = None; return np.frombuffer(self.f[k].read(components=4, dtype="f2"), np.float16).reshape(H, W, 4)[::-1].astype(np.float32)
    def volume(self, u): x = self._draw(0, self.p, u, 10); return np.nan_to_num(x[..., :3]), x[..., 3]
    def hands(self, u): return np.nan_to_num(self._draw(1, self.q, u, 6))

def basis(yaw, pitch, roll):
    """degrees; returns right, up, forward (rows) in world space. pitch -90 = straight down."""
    y, p, r = np.radians([yaw, pitch, roll]); f = np.array([np.sin(y) * np.cos(p), np.sin(p), np.cos(y) * np.cos(p)]); R = np.array([np.cos(y), 0, -np.sin(y)]); U = np.cross(f, R); U = np.array([-np.sin(y) * np.sin(p), np.cos(p), -np.cos(y) * np.sin(p)])
    return np.stack([R * np.cos(r) + U * np.sin(r), -R * np.sin(r) + U * np.cos(r), f])
