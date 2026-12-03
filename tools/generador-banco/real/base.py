"""Ayudas para escribir preguntas a mano. La opción correcta se escribe PRIMERO;
el script la baraja de forma determinista y calcula k."""
import random, hashlib
ITEMS, CTX = [], {}
def ctx(id, ti, ty, b, **kw):
    CTX[id] = {"id": id, "ti": ti, "ty": ty, "b": b.strip(), **kw}; return id
def Q(id, c, t, n, q, opts, e, h, x=None, g=None, keep=False):
    o = list(opts); idx = list(range(len(o)))
    if not keep:
        rnd = random.Random(int(hashlib.md5(id.encode()).hexdigest(), 16)); rnd.shuffle(idx)
    oo = [o[i] for i in idx]; k = idx.index(0)
    it = {"id": id, "c": c, "t": t, "n": n, "q": q.strip(), "o": oo, "k": k, "e": e, "h": h, "r": 1}
    if x: it["x"] = x
    if g: it["g"] = g
    ITEMS.append(it); return it
def QK(id, c, t, n, q, opts, k, e, h, x=None, g=None):
    it = {"id": id, "c": c, "t": t, "n": n, "q": q.strip(), "o": list(opts), "k": k, "e": e, "h": h, "r": 1}
    if x: it["x"] = x
    if g: it["g"] = g
    ITEMS.append(it); return it
