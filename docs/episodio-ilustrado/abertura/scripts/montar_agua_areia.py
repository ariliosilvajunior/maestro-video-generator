"""Abertura água → areia (dono 28/11): tudo muito lento, muitas aproximações (só escala + deslize, nunca girar a imagem)."""
import subprocess, os
A='/tmp/claude-0/-home-user/be8c2ca8-b73c-5f63-95ff-7e1938a7ecc2/scratchpad/ab2/'
O='/tmp/claude-0/-home-user/be8c2ca8-b73c-5f63-95ff-7e1938a7ecc2/scratchpad/ab3/'
TIT='/tmp/claude-0/-home-user/be8c2ca8-b73c-5f63-95ff-7e1938a7ecc2/scratchpad/abertura/tit.mp4'
FPS=30
# (arquivo, ao contrário, lentidão, zoom inicial, zoom final, deslize x de -1..1)
CLIPES=[('rp2-E960.mp4',False,3.5,1.32,1.60, 0.3),
        ('rp2-E951.mp4',False,2.5,1.00,1.22,-0.2),
        ('rp2-E922.mp4',False,2.0,1.05,1.28, 0.3),
        ('rp2-E961.mp4',False,3.0,1.32,1.70, 0.0),
        ('rp2-E923.mp4',False,2.0,1.00,1.25, 0.0),
        ('rp2-E962.mp4',False,3.5,1.40,1.55,-0.2),
        ('E952.mp4',    True, 2.5,1.25,1.00, 0.2),
        ('E953.mp4',    True, 2.0,1.18,1.00, 0.0),
        ('rp2-E930.mp4',True, 2.0,1.10,1.00, 0.0)]
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
partes=[]
for i,(f,rev,k,z0,z1,dx) in enumerate(CLIPES):
    saida=O+f'p{i}.mp4'; partes.append(saida)
    if os.path.exists(saida): continue
    d=dur(A+f)*k; N=int(d*FPS)
    pre=('reverse,' if rev else '')+f'scale=1280:720,setpts={k}*PTS,minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,scale=2560:1440'
    zp=(f"zoompan=z='{z0}+({z1}-{z0})*on/{N}':x='iw/2-(iw/zoom/2)+({dx})*(iw-iw/zoom)/2*on/{N}':y='ih/2-(ih/zoom/2)':d=1:s=1920x1080:fps={FPS}")
    subprocess.run(['ffmpeg','-y','-v','error','-i',A+f,'-vf',pre+','+zp+',format=yuv420p','-an','-c:v','libx264','-crf','18','-preset','medium',saida],check=True)
    print('parte',i,f,round(d,1),'s',flush=True)
# título
partes.append(O+'tit.mp4')
subprocess.run(['ffmpeg','-y','-v','error','-i',TIT,'-vf',f'scale=1920:1080,fps={FPS},format=yuv420p','-an','-c:v','libx264','-crf','18',O+'tit.mp4'],check=True)
# emendas com fusão de 1 s
X=1.0
ins=[]; [ins.extend(['-i',p]) for p in partes]
fil=''; prev='[0:v]'; t=dur(partes[0])
for j in range(1,len(partes)):
    lab=f'[v{j}]'
    fil+=f"{prev}[{j}:v]xfade=transition=fade:duration={X}:offset={t-X:.3f}{lab};"
    t=t+dur(partes[j])-X; prev=lab
subprocess.run(['ffmpeg','-y','-v','error',*ins,'-filter_complex',fil.rstrip(';'),'-map',prev,'-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p',O+'abertura_agua_areia.mp4'],check=True)
print('total',round(dur(O+'abertura_agua_areia.mp4'),1))
