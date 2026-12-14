"""Desenha a planta baixa de um cômodo como desenho de engenheiro a lápis (grafite) no papel.

Uso: python3 desenhar_planta.py <planta.json> <saida.png>

O JSON descreve o cômodo em METROS, visto de cima. A parede de cima do desenho é a parede do
FUNDO (a que a câmera da imagem-mestre vê de frente); a de baixo é o lado da câmera.
Itens aceitos em "objetos":
  {"tipo":"retangulo","x":..,"y":..,"w":..,"h":..,"rotulo":"MESA"}
  {"tipo":"circulo","x":..,"y":..,"r":..,"rotulo":"MESINHA"}
  {"tipo":"cadeira","x":..,"y":..,"lado":"n|s|l|o","pequena":true}   (lado = para onde fica o encosto)
  {"tipo":"tapete","x":..,"y":..,"w":..,"h":..}
Portas e janelas ficam em "aberturas": {"tipo":"porta|janela","parede":"fundo|esquerda|direita|frente",
  "inicio":m,"largura":m, "abre":"dentro"}; "camera": {"x":..,"y":..,"mira":[x,y]}.
"""
import json, math, random, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ESC = 150          # pixels por metro
MARG = 260
GRAF = (70, 70, 74)
GRAF_CLARO = (120, 120, 126)


def fonte(t):
    for f in ('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',):
        try:
            return ImageFont.truetype(f, t)
        except OSError:
            pass
    return ImageFont.load_default()


def papel(w, h):
    rnd = random.Random(7)
    im = Image.new('RGB', (w, h), (243, 239, 228))
    px = im.load()
    for _ in range(w * h // 6):
        x, y = rnd.randrange(w), rnd.randrange(h)
        v = rnd.randint(-10, 6)
        r, g, b = px[x, y]
        px[x, y] = (r + v, g + v, b + v)
    return im.filter(ImageFilter.GaussianBlur(0.6))


class Lapis:
    def __init__(self, d, seed=1):
        self.d, self.r = d, random.Random(seed)

    def linha(self, a, b, cor=GRAF, larg=3, passes=2):
        for p in range(passes):
            j = lambda: self.r.uniform(-1.6, 1.6)
            n = max(2, int(math.dist(a, b) / 40))
            pts = [(a[0] + (b[0] - a[0]) * i / n + j(), a[1] + (b[1] - a[1]) * i / n + j()) for i in range(n + 1)]
            # o traço passa um pouco da ponta, como à mão
            self.d.line(pts, fill=cor, width=larg if p == 0 else max(1, larg - 1))

    def ret(self, x0, y0, x1, y1, **k):
        for a, b in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))):
            self.linha(a, b, **k)

    def hachura(self, x0, y0, x1, y1, passo=14, cor=GRAF_CLARO):
        for t in range(int(-(y1 - y0)), int(x1 - x0), passo):
            a = (x0 + max(t, 0), y0 + max(-t, 0))
            fim = min(x1 - x0, t + (y1 - y0))
            b = (x0 + fim, y0 + (fim - t))
            self.linha(a, b, cor=cor, larg=1, passes=1)

    def circ(self, cx, cy, r, **k):
        n = 36
        pts = [(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n)) for i in range(n + 1)]
        for i in range(n):
            self.linha(pts[i], pts[i + 1], **k)

    def arco(self, cx, cy, r, a0, a1, **k):
        n = 14
        pts = [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
        for i in range(n):
            self.linha(pts[i], pts[i + 1], **k)


def main(arq, saida):
    p = json.load(open(arq, encoding='utf-8'))
    L, P = p['largura'], p['profundidade']
    global ESC
    ESC = min(150, 1300 / max(L, P))  # o lugar grande cabe no mesmo papel; a letra fica do mesmo tamanho
    W, Hh = int(L * ESC + 2 * MARG + 80), int(P * ESC + 2 * MARG + 200)
    im = papel(W, Hh)
    d = ImageDraw.Draw(im)
    lp = Lapis(d)
    X = lambda m: MARG + m * ESC
    Y = lambda m: MARG + m * ESC
    esp = 0.2 * ESC  # espessura da parede

    # paredes (hachuradas), deixando o vão das aberturas
    paredes = {
        'fundo': ((X(0) - esp, Y(0) - esp), (X(L) + esp, Y(0)), 'h'),
        'frente': ((X(0) - esp, Y(P)), (X(L) + esp, Y(P) + esp), 'h'),
        'esquerda': ((X(0) - esp, Y(0)), (X(0), Y(P)), 'v'),
        'direita': ((X(L), Y(0)), (X(L) + esp, Y(P)), 'v'),
    }
    aberts = p.get('aberturas', [])
    for nome, ((x0, y0), (x1, y1), o) in paredes.items():
        if p.get('sem_paredes'):
            continue
        if nome == 'frente' and p.get('frente_aberta'):
            lp.linha((x0, y0), (x1, y0), cor=GRAF_CLARO, larg=1, passes=1)
            continue
        cortes = sorted((a['inicio'], a['inicio'] + a['largura']) for a in aberts if a['parede'] == nome)
        segs, ini = [], 0.0
        tam = L if o == 'h' else P
        for c0, c1 in cortes:
            segs.append((ini, c0)); ini = c1
        segs.append((ini, tam))
        for s0, s1 in segs:
            if s1 - s0 <= 0:
                continue
            if o == 'h':
                a0, a1 = X(s0) if s0 > 0 else x0, X(s1) if s1 < tam else x1
                lp.ret(a0, y0, a1, y1, larg=4); lp.hachura(a0, y0, a1, y1, passo=10)
            else:
                b0, b1 = Y(s0), Y(s1)
                lp.ret(x0, b0, x1, b1, larg=4); lp.hachura(x0, b0, x1, b1, passo=10)

    for a in aberts:
        w = a['largura'] * ESC
        if a['parede'] in ('fundo', 'frente'):
            yy = Y(0) - esp / 2 if a['parede'] == 'fundo' else Y(P) + esp / 2
            xa, xb = X(a['inicio']), X(a['inicio'] + a['largura'])
            if a['tipo'] == 'janela':
                for dy in (-esp / 2, 0, esp / 2):
                    lp.linha((xa, yy + dy), (xb, yy + dy), larg=2)
            else:  # porta: folha + arco de abertura para dentro
                yb = Y(0) if a['parede'] == 'fundo' else Y(P)
                s = 1 if a['parede'] == 'fundo' else -1
                lp.linha((xa, yb), (xa, yb + s * w), larg=3)
                lp.arco(xa, yb, w, 0 if s > 0 else -90, 90 if s > 0 else 0, larg=1, cor=GRAF_CLARO)
        else:
            xx = X(0) - esp / 2 if a['parede'] == 'esquerda' else X(L) + esp / 2
            ya, yb = Y(a['inicio']), Y(a['inicio'] + a['largura'])
            if a['tipo'] == 'janela':
                for dx in (-esp / 2, 0, esp / 2):
                    lp.linha((xx + dx, ya), (xx + dx, yb), larg=2)
            else:
                xb2 = X(0) if a['parede'] == 'esquerda' else X(L)
                s = 1 if a['parede'] == 'esquerda' else -1
                lp.linha((xb2, ya), (xb2 + s * w, ya), larg=3)
                lp.arco(xb2, ya, w, 0 if s > 0 else 90, 90 if s > 0 else 180, larg=1, cor=GRAF_CLARO)
        if a.get('rotulo'):
            cx = X(a['inicio'] + a['largura'] / 2) if a['parede'] in ('fundo', 'frente') else (X(0) - esp - 20 if a['parede'] == 'esquerda' else X(L) + esp + 20)
            cy = (Y(0) - esp - 40 if a['parede'] == 'fundo' else Y(P) + esp + 30) if a['parede'] in ('fundo', 'frente') else Y(a['inicio'] + a['largura'] / 2)
            ancora = 'mm' if a['parede'] in ('fundo', 'frente') else ('rm' if a['parede'] == 'esquerda' else 'lm')
            d.text((cx, cy), a['rotulo'], fill=GRAF, font=fonte(24), anchor=ancora)

    for o in p.get('objetos', []):
        t = o['tipo']
        if t == 'tapete':
            x0, y0, x1, y1 = X(o['x']), Y(o['y']), X(o['x'] + o['w']), Y(o['y'] + o['h'])
            lp.ret(x0, y0, x1, y1, cor=GRAF_CLARO, larg=1)
            for k in range(1, int((x1 - x0) / 22)):
                lp.linha((x0 + k * 22, y0 + 4), (x0 + k * 22, y1 - 4), cor=(170, 170, 175), larg=1, passes=1)
        elif t == 'retangulo':
            x0, y0, x1, y1 = X(o['x']), Y(o['y']), X(o['x'] + o['w']), Y(o['y'] + o['h'])
            lp.ret(x0, y0, x1, y1, larg=3)
            if o.get('gavetas'):  # lado das gavetas: risquinhos de puxador
                lado = o['gavetas']
                for k in range(3):
                    if lado in ('o', 'l'):
                        xx = x0 + 12 if lado == 'o' else x1 - 12
                        yy = y0 + (y1 - y0) * (0.2 + 0.25 * k)
                        lp.linha((xx, yy - 8), (xx, yy + 8), larg=2, passes=1)
            if o.get('rotulo'):
                d.text(((x0 + x1) / 2, (y0 + y1) / 2), o['rotulo'], fill=GRAF, font=fonte(22), anchor='mm')
        elif t == 'circulo':
            cx, cy, r = X(o['x']), Y(o['y']), o['r'] * ESC
            lp.circ(cx, cy, r, larg=3)
            if o.get('rotulo'):
                d.text((cx, cy), o['rotulo'], fill=GRAF, font=fonte(20), anchor='mm')
        elif t == 'cadeira':
            s = (0.32 if o.get('pequena') else 0.45) * ESC
            cx, cy = X(o['x']), Y(o['y'])
            lp.ret(cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2, larg=2)
            e = {'n': ((cx - s / 2, cy - s / 2), (cx + s / 2, cy - s / 2)), 's': ((cx - s / 2, cy + s / 2), (cx + s / 2, cy + s / 2)),
                 'o': ((cx - s / 2, cy - s / 2), (cx - s / 2, cy + s / 2)), 'l': ((cx + s / 2, cy - s / 2), (cx + s / 2, cy + s / 2))}[o['lado']]
            lp.linha(*e, larg=6)

        elif t == 'parede':  # parede interna: de (x,y) a (x2,y2), com vãos opcionais
            a, b = (X(o['x']), Y(o['y'])), (X(o['x2']), Y(o['y2']))
            e2 = 0.15 * ESC / 2
            if a[0] == b[0]:
                lp.ret(a[0] - e2, a[1], a[0] + e2, b[1], larg=3); lp.hachura(a[0] - e2, a[1], a[0] + e2, b[1], passo=10)
            else:
                lp.ret(a[0], a[1] - e2, b[0], a[1] + e2, larg=3); lp.hachura(a[0], a[1] - e2, b[0], a[1] + e2, passo=10)
            if o.get('rotulo'):
                d.text(((a[0] + b[0]) / 2 + 30, (a[1] + b[1]) / 2), o['rotulo'], fill=GRAF, font=fonte(20), anchor='lm')
        elif t == 'arvore':
            cx, cy, r = X(o['x']), Y(o['y']), o.get('r', 1.2) * ESC
            for k in range(3):
                lp.circ(cx, cy, r * (1 - 0.18 * k), larg=1, cor=GRAF_CLARO)
            d.text((cx, cy), o.get('rotulo', 'ÁRVORE'), fill=GRAF, font=fonte(20), anchor='mm')
        elif t == 'cerca':
            pts = [(X(a), Y(b)) for a, b in o['pontos']]
            for i in range(len(pts) - 1):
                (ax, ay), (bx, by) = pts[i], pts[i + 1]
                n = max(1, int(math.dist(pts[i], pts[i + 1]) / 24))
                for k in range(0, n, 2):
                    lp.linha((ax + (bx - ax) * k / n, ay + (by - ay) * k / n), (ax + (bx - ax) * (k + 1) / n, ay + (by - ay) * (k + 1) / n), larg=2, passes=1)
            if o.get('rotulo'):
                d.text((pts[0][0], pts[0][1] - 22), o['rotulo'], fill=GRAF, font=fonte(20), anchor='lm')
        elif t == 'predio':  # construção vista de cima: paredes hachuradas, portas (P) e janelas (J) em cada lado
            x0, y0, x1, y1 = X(o['x']), Y(o['y']), X(o['x'] + o['w']), Y(o['y'] + o['h'])
            e2 = 0.25 * ESC
            lp.ret(x0, y0, x1, y1, larg=4); lp.ret(x0 + e2, y0 + e2, x1 - e2, y1 - e2, larg=2)
            lp.hachura(x0, y0, x1, y0 + e2, passo=10); lp.hachura(x0, y1 - e2, x1, y1, passo=10)
            lp.hachura(x0, y0, x0 + e2, y1, passo=10); lp.hachura(x1 - e2, y0, x1, y1, passo=10)
            for tipo, lado, pos, larg in [('P',) + tuple(q) for q in o.get('portas', [])] + [('J',) + tuple(q) for q in o.get('janelas', [])]:
                if lado in ('frente', 'fundo'):
                    yy = y1 if lado == 'frente' else y0
                    xa, xb = X(o['x'] + pos), X(o['x'] + pos + larg)
                    d.rectangle([xa, min(yy, yy - e2 if lado == 'frente' else yy + e2), xb, max(yy, yy - e2 if lado == 'frente' else yy + e2)], fill=(243, 239, 228))
                    if tipo == 'J':
                        for k in (0.25, 0.5, 0.75):
                            yk = yy + (-e2 if lado == 'frente' else e2) * k
                            lp.linha((xa, yk), (xb, yk), larg=2, passes=1)
                    else:
                        s2 = 1 if lado == 'frente' else -1
                        lp.linha((xa, yy), (xa, yy + s2 * (xb - xa)), larg=3, passes=1)
                        lp.arco(xa, yy, xb - xa, 0 if s2 > 0 else -90, 90 if s2 > 0 else 0, larg=1, cor=GRAF_CLARO)
                else:
                    xx = x0 if lado == 'esquerda' else x1
                    ya, yb = Y(o['y'] + pos), Y(o['y'] + pos + larg)
                    d.rectangle([min(xx, xx + (e2 if lado == 'esquerda' else -e2)), ya, max(xx, xx + (e2 if lado == 'esquerda' else -e2)), yb], fill=(243, 239, 228))
                    if tipo == 'J':
                        for k in (0.25, 0.5, 0.75):
                            xk = xx + (e2 if lado == 'esquerda' else -e2) * k
                            lp.linha((xk, ya), (xk, yb), larg=2, passes=1)
                    else:
                        s2 = -1 if lado == 'esquerda' else 1
                        lp.linha((xx, ya), (xx + s2 * (yb - ya), ya), larg=3, passes=1)
            if o.get('rotulo'):
                d.text(((x0 + x1) / 2, (y0 + y1) / 2), o['rotulo'], fill=GRAF, font=fonte(24), anchor='mm')
        elif t == 'texto':
            d.text((X(o['x']), Y(o['y'])), o['rotulo'], fill=GRAF, font=fonte(20), anchor='mm')

    # câmera da imagem-mestre: símbolo + cone de visão
    c = p.get('camera')
    if c:
        cx, cy = X(c['x']), Y(c['y'])
        mx, my = X(c['mira'][0]), Y(c['mira'][1])
        ang = math.atan2(my - cy, mx - cx)
        for da in (-0.45, 0.45):
            lp.linha((cx, cy), (cx + 1.6 * ESC * math.cos(ang + da), cy + 1.6 * ESC * math.sin(ang + da)), cor=GRAF_CLARO, larg=1, passes=1)
        lp.ret(cx - 22, cy - 14, cx + 22, cy + 14, larg=3)
        d.text((cx, cy + 40), 'CÂMERA', fill=GRAF, font=fonte(22), anchor='mm')

    # cotas
    yc = Y(P) + esp + 210
    lp.linha((X(0), yc), (X(L), yc), larg=1, passes=1)
    for xx in (X(0), X(L)):
        lp.linha((xx, yc - 12), (xx, yc + 12), larg=1, passes=1)
    d.text(((X(0) + X(L)) / 2, yc - 20), f"{L:.2f} m".replace('.', ','), fill=GRAF, font=fonte(24), anchor='mm')
    xc = X(L) + esp + 150
    lp.linha((xc, Y(0)), (xc, Y(P)), larg=1, passes=1)
    for yy in (Y(0), Y(P)):
        lp.linha((xc - 12, yy), (xc + 12, yy), larg=1, passes=1)
    d.text((xc + 20, (Y(0) + Y(P)) / 2), f"{P:.2f} m".replace('.', ','), fill=GRAF, font=fonte(24), anchor='lm')

    d.text((MARG - esp, Hh - 90), p['titulo'], fill=GRAF, font=fonte(30), anchor='lm')
    im.save(saida)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
