import json, re
BIG = re.compile(r"(?<![\d.,])(\d{5,})(?![\d.,])")
def sep(m):
    return f"{int(m.group(1)):,}".replace(",", ".")
def fix(s): return BIG.sub(sep, s) if isinstance(s, str) else s
for a in ["mat", "cie", "lec", "soc", "ing"]:
    d = json.load(open(f"out/{a}.json"))
    for it in d["items"]:
        it["q"] = fix(it["q"]); it["o"] = [fix(o) for o in it["o"]]; it["e"] = fix(it["e"])
    json.dump(d, open(f"../../src/data/bank/{a}.json", "w"), ensure_ascii=False, separators=(",", ":"))
    print(a, len(d["items"]))
