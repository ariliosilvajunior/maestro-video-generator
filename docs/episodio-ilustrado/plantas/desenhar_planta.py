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
