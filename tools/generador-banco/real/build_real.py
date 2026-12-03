"""Agrega las preguntas «tipo examen real» al banco y genera unal.json.
Uso: python3 tools/generador-banco/real/build_real.py (desde la raíz del proyecto o esta carpeta)"""
import json, os, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import base
import r_lec, r_mat, r_soc, r_cie, r_ing, u_texto, u_areas, u_imagen  # noqa
import v5_mat, v5_cie_a, v5_cie_b, v5_lec_a, v5_lec_b, v5_lec_c, v5_soc  # noqa
import re
BANK = os.path.join(HERE, "..", "..", "..", "src", "data", "bank")
PFX = {"rl": "lec", "rm": "mat", "rs": "soc", "rc": "cie", "ri": "ing", "u": "unal", "l5": "lec", "m5": "mat", "s5": "soc", "c5": "cie", "c5b": "cie"}
OWN_CTX = ("rl-", "ri-", "l5-", "s5-", "c5-")
area = lambda id: PFX[id.split("-")[0]]
ids = [it["id"] for it in base.ITEMS]
dup = [k for k, v in collections.Counter(ids).items() if v > 1]
assert not dup, dup
for it in base.ITEMS:
    assert 0 <= it["k"] < len(it["o"]), it["id"]
    assert len(set(it["o"])) == len(it["o"]), ("opciones repetidas", it["id"])
    if it.get("x"): assert it["x"] in base.CTX, it["id"]
by = collections.defaultdict(list)
for it in base.ITEMS: by[area(it["id"])].append(it)
cx = collections.defaultdict(dict)
for k, c in base.CTX.items(): cx[area(k)][k] = {kk: vv for kk, vv in c.items() if kk != "id"}
# ---------------- Depuración del banco generado: quita variantes repetidas ----------------
# El banco original (build_bank.py) se regenera con las mismas semillas, así que esta depuración
# es determinista. K = máximo de variantes por plantilla; CAPS = máximo por tema para los temas
# más inflados (se eligen repartidas, no las primeras).
K = {"mat": 2, "lec": 2, "soc": 2, "cie": 2, "ing": 3}
CAPS = {"lec": {"l-conect": 30, "l-falacias": 30}, "soc": {"s-persp": 60, "s-sist": 60}, "cie": {"c-cine": 18, "c-din": 22}, "ing": {"i-p1": 60, "i-p4": 60}}
LEC_SIN_TEXTO_MAX = 15
norm = lambda q: re.sub(r"[\d.,$%]+", "#", q)[:60]
def repartir(lst, cap):
    if len(lst) <= cap: return lst
    step = len(lst) / cap
    return [lst[int(i * step)] for i in range(cap)]
def depurar(a, items):
    seen = collections.Counter(); out = []
    for it in items:
        key = norm(it["q"]) + "|" + (it.get("x") or "")
        seen[key] += 1
        if seen[key] <= K[a]: out.append(it)
    for tema, cap in CAPS.get(a, {}).items():
        grupo = [it for it in out if it["t"] == tema]
        keep = {it["id"] for it in repartir(grupo, cap)}
        out = [it for it in out if it["t"] != tema or it["id"] in keep]
    if a == "lec":  # preguntas de lectura sin texto (fuera de conectores/falacias): pocas
        sueltas = [it for it in out if not it.get("x") and it["t"] not in ("l-conect", "l-falacias")]
        keep = {it["id"] for it in repartir(sueltas, LEC_SIN_TEXTO_MAX)}
        out = [it for it in out if it.get("x") or it["t"] in ("l-conect", "l-falacias") or it["id"] in keep]
    # Explicaciones genéricas muy repetidas: se anteponen la respuesta correcta para que cada una sea propia
    rep = collections.Counter(it["e"] for it in out)
    for it in out:
        if rep[it["e"]] > 8 and not it["e"].startswith("Correcta:"):
            it["e"] = f"Correcta: «{it['o'][it['k']].rstrip('.')}». " + it["e"]
    return out

for a in ["mat", "lec", "soc", "cie", "ing"]:
    p = os.path.join(BANK, f"{a}.json"); d = json.load(open(p))
    gen = depurar(a, [it for it in d["items"] if not it.get("r")])
    d["items"] = gen + by[a]
    usados = {it.get("x") for it in d["items"] if it.get("x")}
    d["ctx"] = {k: v for k, v in d["ctx"].items() if not k.startswith(OWN_CTX) and k in usados}
    d["ctx"].update(cx[a])
    json.dump(d, open(p, "w"), ensure_ascii=False, separators=(",", ":"))
    print(a, "generadas tras depurar:", len(gen), "| nuevas tipo examen:", len(by[a]), "| total:", len(d["items"]), "| textos/contextos:", len(d["ctx"]))
json.dump({"area": "unal", "ctx": cx["unal"], "items": by["unal"]}, open(os.path.join(BANK, "unal.json"), "w"), ensure_ascii=False, separators=(",", ":"))
print("unal:", len(by["unal"]), collections.Counter(it["c"] for it in by["unal"]))
print("posición de la correcta:", collections.Counter(it["k"] for it in base.ITEMS))
