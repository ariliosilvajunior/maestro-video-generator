"""Aplica no Painel as cenas do Ep05 refeitas pela narração v3 (14/12/2026).
Mantém do jeito que está toda cena já gerada; nas que faltam põe a planta (PLxx) e segura a sala reformada até a CE08-R ser aprovada.
Uso: python3 aplicar_ep05_v3.py [enviar]"""
import re, sys
import ep4
sys.argv, _args = [sys.argv[0]], sys.argv[1:]
import cenas_ep05 as e5
from angulos_ep04 import get, post

PLANTA = {"CE08-R": "PL08", "CE01-R": "PL01", "CE06-T": "PL06", "CE39": "PL39", "CE40": "PL40"}
FRASE_PLANTA = (" The LAST attached image is a pencil floor plan of this place seen from above (the top of the drawing is the wall the camera faces, the "
                "CÂMERA mark shows where the camera stands): use it ONLY to put the walls, the door, the windows and every piece of furniture in exactly "
                "those positions and sizes; never draw pencil lines, paper, labels or the plan itself in the picture.")
ESPERA = "NÃO GERAR ainda — espera a CE08-R (sala reformada) ser aprovada no Kit · "


def planta(lugar):
    return next((v for k, v in PLANTA.items() if lugar == k or lugar.startswith(k + "-")), None)


def preparar():
    novas = e5.montar()
    lugar = {s["cod"]: s["lugar"] for s in ep4.S}
    for c in novas:
        lg = lugar[c["codigo"]]
        if c["codigo"] in ("E021g", "E038", "E084"):  # a sala inteira: EDITAR a câmera única, nunca criar outra (revisor 14/12)
            objs = re.search(r"ANEXAR (.*?) · salvar", c["obs"]).group(1).split(" + ")[1:]
            c["obs"] = f"ABRIR CE08-R · EDITAR (clicar na imagem → 'O que você quer mudar?') · ANEXAR {' + '.join(objs)} · salvar como rp5-{c['codigo']}"
        pl = planta(lg)
        if pl:
            c["obs"] = c["obs"].replace(" · salvar como", f" + {pl} · salvar como")
            c["imagem"] = c["imagem"].rstrip() + FRASE_PLANTA
        if lg == "CE08-R":
            c["obs"] = ESPERA + c["obs"]
    return novas


if __name__ == "__main__":
    novas = preparar()
    e = next(x for x in get("/producao-videos/automacao") if x["chave"] == "rp-ep05")
    velhas = {c["codigo"]: c for c in e["cenas"]}
    final = []
    for c in novas:
        v = velhas.get(c["codigo"])
        if v and v.get("situacao") not in ("falta", "refazer"):
            final.append(v)  # já gerada: fica como está
        else:
            if v:
                c["historico"] = v.get("historico") or []
            final.append(c)
    sobra = [k for k in velhas if k not in {c["codigo"] for c in final}]
    print(len(final), "cenas; mantidas como estão:", [c["codigo"] for c in final if c is velhas.get(c["codigo"])], "; sobrando:", sobra)
    if _args == ["enviar"]:
        limpa = [{k: v for k, v in c.items() if not k.startswith(("drive_", "salvar_")) and k != "alertas"} for c in final]
        post({"chave": "rp-ep05", "cenas": limpa})
        print("enviado")
