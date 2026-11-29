"""Abertura com a câmera no ritmo da música (dono 29/11): aproximação lenta contínua + 'empurrão' de câmera em cada batida
forte (mais forte no clímax dos tambores), emendas nas frases da música. Sem girar a imagem."""
import subprocess, numpy as np, librosa, cv2, os
O='/tmp/claude-0/-home-user/be8c2ca8-b73c-5f63-95ff-7e1938a7ecc2/scratchpad/ab3/'; A=O+'../ab2/'
FPS=30; W,H=1920,1080
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
# 1) recorte da música: começo (água e cidade subindo) + clímax (areia) + final (deserto e título)
y,sr=librosa.load(O+'musica.wav',sr=22050,mono=True)
_,bf=librosa.beat.beat_track(y=y,sr=sr); bt=librosa.frames_to_time(bf,sr=sr)
perto=lambda x: float(bt[np.argmin(abs(bt-x))])
SEG=[(0.0,perto(62)),(perto(150),perto(180)),(perto(195),214.0)]; XF=1.5
fil=''; ins=[]
for i,(a,b) in enumerate(SEG):
    fil+=f'[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[s{i}];'
fil+=f'[s0][s1]acrossfade=d={XF}[x1];[x1][s2]acrossfade=d={XF},afade=t=out:st=0:d=0.01[a]'
subprocess.run(['ffmpeg','-y','-v','error','-i',O+'musica.wav','-filter_complex',fil,'-map','[a]',O+'musica_corte.wav'],check=True)
TM=dur(O+'musica_corte.wav'); L1=SEG[0][1]-SEG[0][0]; L2=SEG[1][1]-SEG[1][0]-XF
print('música', round(TM,1), 'blocos', round(L1,1), round(L1+L2,1))
# batidas da música recortada
y2,_=librosa.load(O+'musica_corte.wav',sr=22050,mono=True)
on=librosa.onset.onset_strength(y=y2,sr=sr)
# batidas do original levadas para a linha do tempo do recorte (o beat_track no recorte voltou vazio)
on0=librosa.onset.onset_strength(y=y,sr=sr); f0=on0[bf]/on0[bf].max()
bt2=[]; fs=[]; desl=0.0
for i,(a,b) in enumerate(SEG):
    for tb,f in zip(bt,f0):
        if a<=tb<b: bt2.append(tb-a+desl); fs.append(f)
    desl+=b-a-XF
bt2=np.array(bt2); fs=np.array(fs)
print('batidas', len(bt2))
# 2) planos e quanto tempo cada um ocupa (somam a música; fusões de 1 s)
PLANOS=[('rp2-E960.mp4',False,'A',1.32,1.55),('rp2-E951.mp4',False,'A',1.00,1.18),('rp2-E922.mp4',False,'A',1.05,1.22),
        ('rp2-E961.mp4',False,'A',1.32,1.62),('rp2-E923.mp4',False,'A',1.00,1.22),
        ('rp2-E962.mp4',False,'B',1.38,1.55),('E952.mp4',True,'B',1.22,1.00),('E953.mp4',True,'B',1.15,1.00),
        ('rp2-E930.mp4',True,'C',1.10,1.00)]
TIT=7.0; X=1.0
blocos={'A':L1,'B':L2,'C':TM-L1-L2-TIT}
pesoA={'rp2-E960.mp4':1.4,'rp2-E951.mp4':1.1,'rp2-E922.mp4':0.8,'rp2-E961.mp4':1.2,'rp2-E923.mp4':0.9}
durs=[]
for f,_,blk,_,_ in PLANOS:
    grupo=[p for p in PLANOS if p[2]==blk]; pes=[pesoA.get(p[0],1.0) for p in grupo]
    durs.append(blocos[blk]*pesoA.get(f,1.0)/sum(pes)+X)
# 3) cada plano desacelerado até a duração dele (interpolação de quadros)
base=[]
for i,((f,rev,_,_,_),d) in enumerate(zip(PLANOS,durs)):
    s=O+f'r{i}.mp4'; base.append(s)
    k=d/dur(A+f)
    vf=('reverse,' if rev else '')+f'scale=1280:720,setpts={k:.4f}*PTS,minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1'
    subprocess.run(['ffmpeg','-y','-v','error','-i',A+f,'-vf',vf,'-an','-c:v','libx264','-crf','16',s],check=True)
    print('plano',i,f,round(d,1),flush=True)
# 4) câmera no ritmo: zoom(t) = aproximação lenta do plano + empurrão em cada batida forte
def empurrao(t):
    z=0.0
    for tb,f in zip(bt2,fs):
        if f<0.45 or tb>t or t-tb>0.9: continue
        amp=0.018+0.035*f*(1.6 if L1<tb<L1+L2 else 1.0)   # clímax (tambores) mais forte
        x=(t-tb)/0.9; z+=amp*np.sin(np.pi*min(1,x))*np.exp(-2.2*x)
    return z
tit=cv2.imread(O+'titulo.png',cv2.IMREAD_UNCHANGED)
proc=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',O+'musica_corte.wav',
                       '-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-shortest',O+'abertura_ritmo.mp4'],stdin=subprocess.PIPE)
def quadros(path):
    cap=cv2.VideoCapture(path)
    while True:
        ok,fr=cap.read()
        if not ok: break
        yield fr
def camera(fr,z,dx=0.0):
    h,w=fr.shape[:2]; cw,ch=w/z,h/z; cx=w/2+dx*(w-cw)/2; cy=h/2
    x0=int(max(0,min(w-cw,cx-cw/2))); y0=int(max(0,min(h-ch,cy-ch/2)))
    return cv2.resize(fr[y0:y0+int(ch),x0:x0+int(cw)],(W,H),interpolation=cv2.INTER_CUBIC)
T=0.0; anterior=None
for i,(p,(f,rev,blk,z0,z1)) in enumerate(zip(base,PLANOS)):
    fr=list(quadros(p)); n=len(fr); dx=(0.25,-0.2,0.25,0,0,-0.2,0.2,0,0)[i]
    saida=[]
    for j,q in enumerate(fr):
        t=T+j/FPS; z=z0+(z1-z0)*j/max(1,n-1)+empurrao(t)
        saida.append(camera(q,max(1.0,z),dx*j/max(1,n-1)))
    nx=int(X*FPS)
    if anterior is not None:
        for j in range(nx):
            a=j/nx; saida[j]=cv2.addWeighted(anterior[j],1-a,saida[j],a,0)
    corte=len(saida)-nx if i<len(base)-1 else len(saida)
    for q in saida[:corte]: proc.stdin.write(q.tobytes())
    anterior=saida[corte:]; T+=corte/FPS
# título sobre o último quadro do deserto
ult=anterior[-1] if anterior else saida[-1]
nT=int(TIT*FPS)
for j in range(nT):
    t=T+j/FPS; q=camera(ult,1.0+0.04*j/nT+empurrao(t)*0.6)
    a=min(1,max(0,(j/FPS-0.8)/1.5))
    al=(tit[:,:,3:4]/255.0)*a; q=(q*(1-al)+tit[:,:,:3]*al).astype(np.uint8)
    if j/FPS>TIT-1: q=(q*max(0,(TIT-j/FPS))).astype(np.uint8)
    proc.stdin.write(q.tobytes())
proc.stdin.close(); proc.wait()
print('pronto', round(dur(O+'abertura_ritmo.mp4'),1))
