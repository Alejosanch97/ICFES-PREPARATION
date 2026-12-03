"""Figuras SVG simples para preguntas (geometría, modelos de ciencias). Devuelven el dict g."""
INK = "#1f2328"; RED = "#c93b3b"; BLUE = "#2b59c3"; GREEN = "#17866b"; GOLD = "#b8741a"; GRAY = "#9a9384"

def svg(w, h, body, title=""):
    s = f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" font-family="Inter, Arial, sans-serif" font-size="13">{body}</svg>'
    return {"type": "svg", "title": title, "svg": s}

def t(x, y, s, size=13, anchor="middle", color=INK, weight="600"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{color}" font-weight="{weight}">{s}</text>'
def line(x1, y1, x2, y2, color=INK, w=2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{w}"{d}/>'
def poly(pts, fill="none", color=INK, w=2):
    return f'<polygon points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="{fill}" stroke="{color}" stroke-width="{w}"/>'
def rect(x, y, w, h, fill="none", color=INK, sw=2, rx=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{color}" stroke-width="{sw}" rx="{rx}"/>'
def circle(cx, cy, r, fill="none", color=INK, w=2):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{color}" stroke-width="{w}"/>'
def arrow(x1, y1, x2, y2, color=INK, w=2.5, label="", lx=0, ly=-8):
    import math
    a = math.atan2(y2 - y1, x2 - x1); L = 9
    p1 = (x2 - L * math.cos(a - .4), y2 - L * math.sin(a - .4)); p2 = (x2 - L * math.cos(a + .4), y2 - L * math.sin(a + .4))
    s = line(x1, y1, x2, y2, color, w) + f'<polygon points="{x2},{y2} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{color}"/>'
    if label: s += t((x1 + x2) / 2 + lx, (y1 + y2) / 2 + ly, label, 12, color=color)
    return s
def path(d, fill="none", color=INK, w=2):
    return f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{w}"/>'

def box_particles(x, y, w, h, pts, color=BLUE, label=""):
    s = rect(x, y, w, h, "#fff")
    s += "".join(circle(x + px * w, y + py * h, 5, color, color, 1) for px, py in pts)
    if label: s += t(x + w / 2, y + h + 18, label, 12)
    return s

def bulb(cx, cy, on=True):
    return circle(cx, cy, 11, "#ffe68a" if on else "#eee") + t(cx, cy + 4, "✱" if on else "", 11)
def battery(x, y):
    return line(x, y - 12, x, y + 12, INK, 3) + line(x + 8, y - 6, x + 8, y + 6, INK, 5) + t(x + 4, y - 18, "+  −", 10)
