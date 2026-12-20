import math, itertools, json
from PIL import Image, ImageDraw, ImageFont

LIGHT = {"cloud":"#A94F08","web":"#0F7A85","desk":"#2F4FB5","mob":"#7A3AA6","chrome":"#27703D","neutral":"#44504B"}
DARK  = {"cloud":"#F0924E","web":"#4FB8C4","desk":"#8AA2F0","mob":"#C78EE6","chrome":"#73C98D","neutral":"#9FB0A9"}
BG = {"light":{"paper":"#F2F3F4","surface":"#FFFFFF"},"dark":{"paper":"#111416","surface":"#191D20"}}

def hex2srgb(h):
    h=h.lstrip('#'); return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))
def srgb2lin(c): return c/12.92 if c<=0.04045 else ((c+0.055)/1.055)**2.4
def lin2srgb(c):
    c=max(0,min(1,c)); return 12.92*c if c<=0.0031308 else 1.055*c**(1/2.4)-0.055
def lin(rgb): return tuple(srgb2lin(c) for c in rgb)
def lin2xyz(r,g,b):
    X=0.4124564*r+0.3575761*g+0.1804375*b
    Y=0.2126729*r+0.7151522*g+0.0721750*b
    Z=0.0193339*r+0.1191920*g+0.9503041*b
    return X,Y,Z
def xyz2lab(X,Y,Z):
    Xn,Yn,Zn=0.95047,1.0,1.08883
    def f(t): return t**(1/3) if t>(6/29)**3 else t/(3*(6/29)**2)+4/29
    fx,fy,fz=f(X/Xn),f(Y/Yn),f(Z/Zn)
    return (116*fy-16, 500*(fx-fy), 200*(fy-fz))
def hex2lab(h):
    r,g,b=lin(hex2srgb(h)); return xyz2lab(*lin2xyz(r,g,b))

def ciede2000(L1,a1,b1,L2,a2,b2):
    kL=kC=kH=1.0
    C1=math.hypot(a1,b1); C2=math.hypot(a2,b2); Cb=(C1+C2)/2
    G=0.5*(1-math.sqrt(Cb**7/(Cb**7+25**7))) if Cb>0 else 0.5*1
    a1p=(1+G)*a1; a2p=(1+G)*a2
    C1p=math.hypot(a1p,b1); C2p=math.hypot(a2p,b2)
    def hp(ap,bp):
        if ap==0 and bp==0: return 0
        h=math.degrees(math.atan2(bp,ap)); return h+360 if h<0 else h
    h1p=hp(a1p,b1); h2p=hp(a2p,b2)
    dLp=L2-L1; dCp=C2p-C1p
    if C1p*C2p==0: dhp=0
    else:
        dh=h2p-h1p
        if dh>180: dh-=360
        elif dh<-180: dh+=360
        dhp=dh
    dHp=2*math.sqrt(C1p*C2p)*math.sin(math.radians(dhp)/2)
    Lbp=(L1+L2)/2; Cbp=(C1p+C2p)/2
    if C1p*C2p==0: hbp=h1p+h2p
    else:
        if abs(h1p-h2p)>180: hbp=(h1p+h2p+360)/2 if (h1p+h2p)<360 else (h1p+h2p-360)/2
        else: hbp=(h1p+h2p)/2
    T=(1-0.17*math.cos(math.radians(hbp-30))+0.24*math.cos(math.radians(2*hbp))
       +0.32*math.cos(math.radians(3*hbp+6))-0.20*math.cos(math.radians(4*hbp-63)))
    dTheta=30*math.exp(-(((hbp-275)/25)**2))
    Rc=2*math.sqrt(Cbp**7/(Cbp**7+25**7))
    Sl=1+(0.015*(Lbp-50)**2)/math.sqrt(20+(Lbp-50)**2)
    Sc=1+0.045*Cbp; Sh=1+0.015*Cbp*T
    Rt=-math.sin(math.radians(2*dTheta))*Rc
    return math.sqrt((dLp/(kL*Sl))**2+(dCp/(kC*Sc))**2+(dHp/(kH*Sh))**2
                     +Rt*(dCp/(kC*Sc))*(dHp/(kH*Sh)))
def dE(h1,h2):
    return ciede2000(*hex2lab(h1),*hex2lab(h2))

# WCAG contrast
def rellum(h):
    r,g,b=lin(hex2srgb(h)); return 0.2126*r+0.7152*g+0.0722*b
def contrast(h1,h2):
    a,b=rellum(h1),rellum(h2); L1,L2=max(a,b),min(a,b); return (L1+0.05)/(L2+0.05)

# Machado 2009 severity 1.0 CVD matrices (operate on linear RGB)
CVD={
"protan":[[0.152286,1.052583,-0.204868],[0.114503,0.786281,0.099216],[-0.003882,-0.048116,1.051998]],
"deutan":[[0.367322,0.860646,-0.227968],[0.280085,0.672501,0.047413],[-0.011820,0.042940,0.968881]],
"tritan":[[1.255528,-0.076749,-0.178779],[-0.078411,0.930809,0.147602],[0.004733,0.691367,0.303900]],
}
def simulate(h,kind):
    r,g,b=lin(hex2srgb(h)); M=CVD[kind]
    o=[sum(M[i][j]*[r,g,b][j] for j in range(3)) for i in range(3)]
    return tuple(round(lin2srgb(c)*255) for c in o)
def rgb2hex(rgb): return '#%02X%02X%02X'%tuple(max(0,min(255,c)) for c in rgb)

def report(name,pal):
    keys=list(pal); print(f"\n===== {name} — pairwise CIEDE2000 (normal vision) =====")
    worst=(999,None)
    for a,b in itertools.combinations(keys,2):
        d=dE(pal[a],pal[b]);
        if d<worst[0]: worst=(d,(a,b))
    # full matrix for the 5 surfaces+neutral
    print("      "+"".join(f"{k[:5]:>7}" for k in keys))
    for a in keys:
        row="".join(f"{dE(pal[a],pal[b]):7.1f}" for b in keys)
        print(f"{a[:5]:>5} {row}")
    print(f"  normal-vision closest pair: {worst[1]} ΔE={worst[0]:.1f}")
    for kind in ("protan","deutan","tritan"):
        sim={k:rgb2hex(simulate(pal[k],kind)) for k in keys}
        w=(999,None)
        for a,b in itertools.combinations(keys,2):
            d=dE(sim[a],sim[b])
            if d<w[0]: w=(d,(a,b))
        print(f"  {kind:7s} closest pair: {w[1]} ΔE={w[0]:.1f}")
    return worst

for name,pal in (("LIGHT",LIGHT),("DARK",DARK)):
    report(name,pal)

print("\n===== WCAG contrast of colored text vs backgrounds (need >=4.5) =====")
for mode,pal,bgs in (("light",LIGHT,BG["light"]),("dark",DARK,BG["dark"])):
    print(f"-- {mode} --")
    for k in pal:
        cp=contrast(pal[k],bgs["paper"]); cs=contrast(pal[k],bgs["surface"])
        flag="" if min(cp,cs)>=4.5 else "  <-- FAIL"
        print(f"  {k:7s} on paper {cp:4.2f}  on surface {cs:4.2f}{flag}")

# ---- swatch simulation image ----
def draw(pal, bg, title, y0, d):
    rows=[("Normal",None),("Protanopia","protan"),("Deuteranopia","deutan"),("Tritanopia","tritan")]
    keys=list(pal); sw=150; sh=64; x0=170; pad=8
    d.text((24,y0+4),title,fill="#111" if bg=="#FFFFFF" else "#EEE")
    d.text((x0,y0+4),"", fill="#111")
    for ci,k in enumerate(keys):
        d.text((x0+ci*(sw+pad)+4,y0+6),k,fill="#111" if bg=="#FFFFFF" else "#EEE")
    for ri,(label,kind) in enumerate(rows):
        yy=y0+28+ri*(sh+pad)
        d.text((24,yy+sh//2-6),label,fill="#111" if bg=="#FFFFFF" else "#EEE")
        for ci,k in enumerate(keys):
            col=pal[k] if kind is None else rgb2hex(simulate(pal[k],kind))
            xx=x0+ci*(sw+pad)
            d.rectangle([xx,yy,xx+sw,yy+sh],fill=col)
            # label text in the swatch for legibility proof
            d.text((xx+6,yy+sh-16),k,fill=bg)
    return y0+28+4*(sh+pad)+20

W=170+6*158+20
img=Image.new("RGB",(W,2*(28+4*72+40)+40),"#FFFFFF")
d=ImageDraw.Draw(img)
y=20
# light block on white
y=draw(LIGHT,"#FFFFFF","LIGHT palette (on #FFF)",y,d)
# dark block: paint a dark panel behind
d.rectangle([0,y-4,W,y+28+4*72+28],fill="#191D20")
draw(DARK,"#191D20","DARK palette (on #191D20)",y,d)
img.save("/tmp/claude-0/s/508529925536/scratchpad/palette-cvd-sim.png")
print("\nwrote palette-cvd-sim.png", img.size)
