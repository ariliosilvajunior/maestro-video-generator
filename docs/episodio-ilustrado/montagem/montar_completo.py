"""Montagem completa de um episódio (formato aprovado pelo dono no Ep01, 29–30/11/2026): começa com um pedaço da história → ABERTURA aprovada → episódio → créditos
subindo (nomes) → trecho do próximo episódio. Som: narração + falas (voz de boneco de feltro) + efeitos + sons de emoção
+ música em algumas cenas + o som que já vem nas cenas do Flow (baixinho, quando tem).

    ELEVENLABS_API_KEY=… CONTENT_FACTORY_API_TOKEN=… python3 montar_completo.py <rp-epXX.json> [tudo|audio|video|juntar]
"""
import json, os, subprocess, sys, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import montar_episodio as M

EP = json.load(open(os.path.join(M.AQUI, sys.argv[1] if len(sys.argv) > 1 and sys.argv[1].endswith('.json') else 'rp-ep01.json')))
D = M.trabalho(EP); run = M.run; dur = M.dur
MUS = {'M1': '1zfyBcapkHKDuMstz0PauFtZ4Lt5DFq2A', 'M2': '1SEbvz3ZHybYGUofwNpzkoFhaUKbxvRVT', 'M3': '1Mzrr2EkcgEL4iwbjYsqzfek1hRHbia69',
       'M4': '1KUSqP2bx_DM0C2L5rY8ZmZ5j0aNwQu2T', 'M5': '15jJXvZRKAk6grmkcdvXbTkKHKIztFRmA', 'M6': '1OBr7iyIAU5m_nxBjCGXmB0JjjY7vczB4',
       'M7': '19RGFdAZB5qzwDYBdiUUXzUrlZavGtIm2', 'M8': '1KUKRhz8j4EL_WJui7HVUBwGB3eNEzvDw'}


def baixar(id_, out):
    if not os.path.exists(out):
        open(out, 'wb').write(M.painel('GET', f'/producao-videos/drive/arquivo/{id_}', bruto=True))
    return out


def musicas():
    os.makedirs(os.path.join(M.AQUI, 'musica'), exist_ok=True)
    for n, i in MUS.items():
        mp3 = os.path.join(M.AQUI, 'musica', n + '.mp3')
        if not os.path.exists(mp3):
            run(['ffmpeg', '-v', 'error', '-y', '-i', baixar(i, D + f'a/{n}.wav'), '-b:a', '192k', mp3])


def ambiente():
    """Som que já vem nos vídeos do Flow, baixinho e no tempo de cada cena (dono: 'se tiver sentido pode usar')."""
    T = json.load(open(D + 'tempos.json')); ts = T['cenas']; arq = {p['codigo']: p['arq'] for p in M.baixar_cenas(EP)}
    plano = [{'codigo': c, 'arq': arq[c]} for c in T['itens']]; ins, fc, lab = [], [], []
    for k, p in enumerate(plano):
        src = D + 'clipes/' + p['arq']
        if not src.endswith('.mp4') or b'audio' not in subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type', '-of', 'csv=p=0', src], capture_output=True).stdout:
            continue
        d = ts[k + 1] - ts[k]; ms = int(ts[k] * 1000); ins += ['-i', src]; j = len(ins) // 2 - 1
        fc.append(f"[{j}:a]aresample=44100,aformat=channel_layouts=stereo,highpass=f=120,atrim=0:{d:.2f},afade=t=in:d=0.3,afade=t=out:st={max(d-0.6,0):.2f}:d=0.6,volume=0.22,adelay={ms}|{ms}[c{j}]")
        lab.append(f'[c{j}]')
    if not lab:
        return None
    fc.append(''.join(lab) + f'amix=inputs={len(lab)}:normalize=0[a]')
    run(['ffmpeg', '-v', 'error', '-y'] + ins + ['-filter_complex', ';'.join(fc), '-map', '[a]', '-ar', '48000', D + 'ambiente.wav'])
    return D + 'ambiente.wav'


def creditos(out, segundos=26):
    """Créditos subindo, como nas séries, sobre a última cena desfocada."""
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    fundo = Image.open(D + 'ultimo.png').convert('RGB').resize((M.W, M.H)).filter(ImageFilter.GaussianBlur(10))
    fundo = Image.blend(fundo, Image.new('RGB', fundo.size, (20, 16, 12)), 0.55)
    fb, fr = ImageFont.truetype(M.FB, 46), ImageFont.truetype(M.FR, 30)
    linhas = list(EP['creditos'])
    while linhas and not linhas[-1]:
        linhas.pop()  # 14/12 (revisor): linha vazia no fim deixava 1,6 s de fundo sem texto
    alto = 64; total = len(linhas) * alto + M.H - 140  # a última linha sai pelo alto bem no fim, sem tela vazia
    pasta = D + 'cred/'; os.makedirs(pasta, exist_ok=True); n = int(segundos * M.FPS)
    for i in range(n):
        im = fundo.copy(); d = ImageDraw.Draw(im); y0 = M.H - (total) * i / n
        for j, t in enumerate(linhas):
            f = fb if (t.isupper() or j == 0) else fr; y = y0 + j * alto
            if -60 < y < M.H + 10 and t:
                w = d.textlength(t, font=f); d.text(((M.W - w) / 2, y), t, font=f, fill=(250, 240, 220))
        im.save(f'{pasta}{i:04d}.png')
    run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(M.FPS), '-i', pasta + '%04d.png', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', out])
    run(['rm', '-rf', pasta])


def teaser(out):
    """Trecho do próximo episódio: 6 cenas do Ep02 + 'No próximo episódio'."""
    t = EP['teaser_proximo']; arqs = {f['nome']: f for f in M.painel('GET', f"/producao-videos/drive/pasta/{t['pasta']}")}
    px = t.get('prefixo', 'rp2-')
    cenas = t['cenas'] or sorted(n[len(px):-4] for n in arqs if n.startswith(px) and n.endswith('.mp4'))[:40:7][:6]
    partes = []
    for k, c in enumerate(cenas):
        f = arqs.get(f'{px}{c}.mp4') or arqs.get(f'{px}{c}.jpg')
        if not f:
            continue
        src = baixar(f['id'], D + 'clipes/' + f['nome']); s = D + f'seg/t{k}.mp4'
        if src.endswith('.jpg'):
            run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-t', '2.6', '-i', src, '-vf', M._kb(2.6, k, 0.08) + ',format=yuv420p', '-an', '-c:v', 'libx264', '-crf', '20', s])
        else:
            run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', f'scale={M.W}:{M.H},fps={M.FPS},setpts=1.3*PTS,trim=0:2.6,setpts=PTS-STARTPTS,format=yuv420p', '-an', '-c:v', 'libx264', '-crf', '20', s])
        partes.append(s)
    if not partes:  # próximo episódio ainda sem cenas: monta sem teaser (entra depois)
        print('teaser: próximo episódio sem cenas — pulei'); return False
    lst = D + 'teaser.txt'; open(lst, 'w').write(''.join(f"file '{p}'\n" for p in partes))
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-vf',
         f"drawbox=y=ih-110:w=iw:h=110:color=black@0.45:t=fill,fade=t=in:d=0.6,fade=t=out:st={2.6*len(partes)-0.8:.2f}:d=0.8",
         '-c:v', 'libx264', '-crf', '20', D + 'teaser_v.mp4'])
    from PIL import Image, ImageDraw, ImageFont
    tx = Image.new('RGBA', (M.W, M.H), (0, 0, 0, 0)); d = ImageDraw.Draw(tx); f = ImageFont.truetype(M.FB, 40)
    s = 'NO PRÓXIMO EPISÓDIO DA RUA DE PEDRA…'; d.text(((M.W - d.textlength(s, font=f)) / 2, M.H - 85), s, font=f, fill=(250, 240, 220)); tx.save(D + 'teaser_txt.png')
    m8 = os.path.join(M.AQUI, 'musica', 'M8.mp3')
    run(['ffmpeg', '-v', 'error', '-y', '-i', D + 'teaser_v.mp4', '-i', D + 'teaser_txt.png', '-i', m8, '-filter_complex',
         f'[0:v][1:v]overlay=0:0,fade=t=out:st={2.6*len(partes)-1.0:.2f}:d=1.0[v];[2:a]atrim=0:30,asetpts=PTS-STARTPTS,volume=0.6,afade=t=out:st={2.6*len(partes)-1.2:.2f}:d=1.2[a0]', '-map', '[v]', '-map', '[a0]', '-shortest',
         '-c:v', 'libx264', '-crf', '20', '-c:a', 'aac', '-b:a', '192k', out])


def folha_roteiro():
    """01/12/2026, dono ("vc tem que fazer as coisas terem sentido… disse que tinha um revisor"): antes de subir qualquer
    versão, sai a FOLHA DE CONFERÊNCIA — cada frase da narração ao lado dos quadros que aparecem enquanto ela toca. O Claude
    e o agente revisor-montagem conferem frase × imagem nessa folha; versão sem a folha conferida não vai para o Drive."""
    from PIL import Image, ImageDraw, ImageFont
    import textwrap
    TL = json.load(open(D + 'timeline.json')); T = json.load(open(D + 'tempos.json')); ts = T['cenas']; itens = T['itens']
    arq = {p['codigo']: p['arq'] for p in M.baixar_cenas(EP)}; pasta = D + 'folha/'; os.makedirs(pasta, exist_ok=True)
    f, fb = ImageFont.truetype(M.FR, 15), ImageFont.truetype(M.FB, 15)
    def quadro(c):
        q = pasta + c + '.jpg'
        if not os.path.exists(q):
            src = D + 'clipes/' + arq[c]
            if src.endswith('.mp4'):
                run(['ffmpeg', '-v', 'error', '-y', '-ss', '1.5', '-i', src, '-frames:v', '1', '-vf', 'scale=280:-1', q])
            else:
                Image.open(src).convert('RGB').resize((280, 157)).save(q)
        return Image.open(q)
    linhas = []
    for b, eb in zip(TL['blocos'], EP['blocos']):
        mostra = [itens[k] for k in range(len(itens)) if ts[k] < b['ini'] + b['dur'] and ts[k + 1] > b['ini']]
        linhas.append((b['ini'], eb.get('texto') or eb.get('tipo', ''), list(dict.fromkeys(mostra))))
    for p0 in range(0, len(linhas), 10):
        parte = linhas[p0:p0 + 10]; S = Image.new('RGB', (1800, 180 * len(parte)), 'white'); d = ImageDraw.Draw(S)
        for r, (ini, txt, cs) in enumerate(parte):
            y = r * 180; d.text((6, y + 4), f'{int(ini // 60)}:{int(ini % 60):02d}', font=fb, fill='black')
            for j, l in enumerate(textwrap.wrap(txt, 60)[:8]):
                d.text((6, y + 24 + j * 18), l, font=f, fill='black')
            for k, c in enumerate(cs[:4]):
                S.paste(quadro(c).resize((280, 157)), (540 + k * 310, y + 4)); d.text((540 + k * 310, y + 162), c, font=fb, fill='black')
        S.save(pasta + f'pagina{p0 // 10:02d}.jpg', quality=75)
    return pasta


def juntar(final):
    """história (começo) → abertura → resto → créditos → próximo episódio."""
    # 30/11/2026, dono: "a abertura está cortada no lugar errado — quando volta, volta num pedaço da outra cena; corte seco
    # onde falo 'por anos'; tem que ter uma pausa antes da abertura". Agora: o corte cai na troca de cena (nunca no meio da
    # fusão), a história escurece devagar com o som baixando, 0,8 s de pausa, abertura, e a volta abre devagar já na
    # cena nova limpa.
    TL = json.load(open(D + 'timeline.json')); T = json.load(open(D + 'tempos.json')); ts = T['cenas']
    # o corte da abertura cai na troca para o 1º pedaço que começa no bloco seguinte
    ini_prox = TL['blocos'][EP['abertura']['depois_do_bloco'] + 1]['ini']
    k = min(range(len(T['itens'])), key=lambda i: abs(ts[i] - ini_prox))
    corte = ts[k]; X = M.XF
    ab = baixar(EP['abertura']['arquivo_drive'], D + 'abertura_1080.mp4')
    norm = lambda i, o, extra='': run(['ffmpeg', '-v', 'error', '-y', '-i', i, '-vf', f'scale={M.W}:{M.H},fps={M.FPS},format=yuv420p{extra}', '-c:v', 'libx264', '-crf', '20',
                                       '-c:a', 'aac', '-ar', '48000', '-ac', '2', '-b:a', '192k', o])
    run(['ffmpeg', '-v', 'error', '-y', '-sseof', '-1.5', '-i', final, '-update', '1', '-q:v', '2', D + 'ultimo.png'])
    dab = dur(ab)
    run(['ffmpeg', '-v', 'error', '-y', '-i', ab, '-filter_complex',
         f"[0:v]scale={M.W}:{M.H},fps={M.FPS},format=yuv420p,tpad=start_duration=0.8:start_mode=add:color=black,fade=t=in:st=0.8:d=0.8[v];"
         f"[0:a]adelay=800|800,afade=t=in:st=0.8:d=0.6,afade=t=out:st={dab+0.8-1.2:.2f}:d=1.2[a]",
         '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '20', '-c:a', 'aac', '-ar', '48000', '-ac', '2', '-b:a', '192k', D + 'j_ab.mp4'])
    run(['ffmpeg', '-v', 'error', '-y', '-i', final, '-t', f'{corte:.3f}', '-vf', f'fade=t=out:st={corte-1.0:.3f}:d=1.0',
         '-af', f'afade=t=out:st={corte-1.2:.3f}:d=1.2', '-c:v', 'libx264', '-crf', '20', '-c:a', 'aac', '-ar', '48000', '-ac', '2', D + 'j1.mp4'])
    run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{corte:.3f}', '-i', final, '-filter_complex',
         f"[0:v]trim=start={X:.3f},setpts=PTS-STARTPTS,tpad=start_duration={X:.3f}:start_mode=clone,fade=t=in:d=1.0[v];[0:a]afade=t=in:d=0.6[a]",
         '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '20', '-c:a', 'aac', '-ar', '48000', '-ac', '2', D + 'j2.mp4'])
    creditos(D + 'cred_v.mp4')
    m1 = os.path.join(M.AQUI, 'musica', 'M1.mp3'); dc = dur(D + 'cred_v.mp4')
    run(['ffmpeg', '-v', 'error', '-y', '-i', D + 'cred_v.mp4', '-i', m1, '-filter_complex', f'[1:a]atrim=0:{dc:.2f},afade=t=in:d=1.5,afade=t=out:st={dc-2:.2f}:d=2,volume=0.7[a]',
         '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-ar', '48000', '-ac', '2', D + 'j_cred.mp4'])
    partes = [D + 'j1.mp4', D + 'j_ab.mp4', D + 'j2.mp4', D + 'j_cred.mp4']
    if teaser(D + 'j_teaser0.mp4') is not False:
        norm(D + 'j_teaser0.mp4', D + 'j_teaser.mp4'); partes.append(D + 'j_teaser.mp4')
    lst = D + 'juntar.txt'; open(lst, 'w').write(''.join(f"file '{p}'\n" for p in partes))
    out = D + EP['titulo'].replace(':', ' -').replace('—', '-') + ' (720p).mp4'
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c:v', 'libx264', '-crf', '20', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out])
    out1080 = out.replace('720p', '1080p')
    run(['ffmpeg', '-v', 'error', '-y', '-i', out, '-vf', 'scale=1920:1080:flags=lanczos', '-c:v', 'libx264', '-b:v', '8M', '-preset', 'veryfast', '-c:a', 'copy', '-movflags', '+faststart', out1080])
    return out, out1080


def tudo_gerado():
    """06/12/2026, dono ("vc deveria ter visto isso antes de montar"): montagem só começa com o episódio COMPLETO — nenhuma
    imagem ou vídeo na fila do robô. Para montar mesmo assim (prévia), passar 'previa' na linha de comando."""
    import urllib.request as _u
    raiz = M.PAINEL.split('/producao-videos')[0]
    h = {'Authorization': 'Bearer ' + os.environ['CONTENT_FACTORY_API_TOKEN']}
    falta = json.load(_u.urlopen(_u.Request(raiz + '/robo-flow/cenas?ep=' + EP['chave'], headers=h), timeout=120))
    if falta:
        raise SystemExit('NÃO MONTEI — ainda falta gerar no Flow: ' + ', '.join(f"{c['codigo']} ({c['tipo']})" for c in falta))


if __name__ == '__main__':
    etapa = next((a for a in sys.argv[1:] if not a.endswith('.json') and a != 'previa'), 'tudo')
    if 'previa' not in sys.argv:
        tudo_gerado()
    musicas()
    if etapa in ('tudo', 'audio'):
        M.audio(EP)
    if etapa == 'juntar':
        print('PRONTO', juntar(D + EP['chave'] + ' - 720p.mp4'), flush=True)
    if etapa in ('tudo', 'video'):
        M.video(EP)
        final = D + EP['chave'] + ' - 720p.mp4'
        amb = ambiente()
        if amb:
            run(['ffmpeg', '-v', 'error', '-y', '-i', final, '-i', amb, '-filter_complex', '[0:a][1:a]amix=inputs=2:normalize=0,loudnorm=I=-16:TP=-1.5[a]',
                 '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', D + 'com_ambiente.mp4'])
            os.replace(D + 'com_ambiente.mp4', final)
        print('FOLHA DE CONFERÊNCIA', folha_roteiro(), flush=True)
        print('PRONTO', juntar(final), flush=True)
