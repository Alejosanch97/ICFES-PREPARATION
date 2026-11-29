"""Utilidades comunes para generar el banco de preguntas tipo Saber 11."""
import random, json, math
from fractions import Fraction

class Bank:
    def __init__(self, area, seed):
        self.area = area
        self.items = []
        self.ctx = {}
        self.rng = random.Random(seed)
        self.seen = set()

    def context(self, cid, title, body, kind="texto", **extra):
        self.ctx[cid] = {"id": cid, "ti": title, "ty": kind, "b": body, **extra}
        return cid

    def add(self, comp, tema, nivel, q, correct, wrong, ex, tip="", ctx=None, g=None, keep_order=False, nopts=None):
        """correct: str, wrong: list[str]. Shuffles unless keep_order."""
        wrong = [w for w in dict.fromkeys(str(w) for w in wrong) if w != str(correct)]
        n = nopts or 4
        if len(wrong) < n - 1:
            wrong = pad(str(correct), wrong, n - 1, self.rng)
        if len(wrong) < n - 1:
            print("  skip:", q[:60]); return False
        opts = [str(correct)] + wrong[: n - 1]
        key = (q, tuple(sorted(opts)))
        if key in self.seen:
            return False
        self.seen.add(key)
        if keep_order:
            order = list(range(n))
        else:
            order = list(range(n)); self.rng.shuffle(order)
        o = [opts[i] for i in order]
        k = order.index(0)
        item = {"id": f"{self.area}-{len(self.items)+1:04d}", "c": comp, "t": tema, "n": nivel, "q": q, "o": o, "k": k, "e": ex}
        if tip: item["h"] = tip
        if ctx: item["x"] = ctx
        if g: item["g"] = g
        self.items.append(item)
        return True

    def dump(self, path):
        with open(path, "w", encoding="utf-8") as f:
            json.dump({"area": self.area, "ctx": self.ctx, "items": self.items}, f, ensure_ascii=False, separators=(",", ":"))
        return len(self.items)


import re
NUM = re.compile(r"-?\d{1,3}(?:\.\d{3})+(?:,\d+)?|-?\d+(?:,\d+)?")

def parse_num(s):
    return float(s.replace(".", "").replace(",", "."))

def pad(correct, wrong, k, rng):
    m = NUM.search(correct)
    out = list(wrong)
    if not m:
        return out
    v = parse_num(m.group())
    dec = "," in m.group()
    tries = 0
    while len(out) < k and tries < 60:
        tries += 1
        f = rng.choice([0.5, 0.8, 0.9, 1.1, 1.2, 1.25, 1.5, 2, 0.75])
        w = v * f
        txt = fmt(round(w, 2) if dec else round(w))
        cand = correct[: m.start()] + txt + correct[m.end():]
        if cand != correct and cand not in out:
            out.append(cand)
    return out

def fmt(x, dec=None):
    """Formato colombiano: 1.234.567,5"""
    if isinstance(x, Fraction):
        x = float(x)
    if dec is None:
        if abs(x - round(x)) < 1e-9:
            s = f"{int(round(x)):,}".replace(",", ".")
            return s
        dec = 2
    s = f"{x:,.{dec}f}"
    s = s.replace(",", "X").replace(".", ",").replace("X", ".")
    if "," in s:
        s = s.rstrip("0").rstrip(",")
    return s

def money(x):
    return "$ " + fmt(round(x))

def pct(x):
    return fmt(x) + " %"

def frac(fr):
    fr = Fraction(fr)
    return f"{fr.numerator}/{fr.denominator}" if fr.denominator != 1 else str(fr.numerator)

def near(rng, v, k=3, spread=(0.15, 0.6), integer=True):
    out = set()
    while len(out) < k:
        f = 1 + rng.choice([-1, 1]) * rng.uniform(*spread)
        w = v * f
        w = round(w) if integer else round(w, 2)
        if w != v and w > 0:
            out.add(w)
    return list(out)
