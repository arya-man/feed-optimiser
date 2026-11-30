import json, sys, math
sys.path.insert(0, '.')
import mesha_engine as m
g = json.load(open(sys.argv[1]))
OV = {"base": {}, "explore": {"settings": {"optMode": "explore"}}, "grains": {"settings": {"concMode": "grains"}},
      "rice": {"settings": {"ricePolish": True}},
      "tight": {"settings": {"lactationMode": "milkEstimate", "milkTarget": 1.8, "greenMaxKg": 1.5}, "rules": {"lateGestConcG": 300}},
      "nomix": {"settings": {"roughageMode": "noMix"}}}
fails = 0
def cmp(name, a, b, tol=1e-6):
    global fails
    ok = (a == b) if isinstance(a, str) or a is None or b is None else abs(a - b) <= tol * max(1, abs(b))
    if not ok:
        fails += 1; print("  MISMATCH", name, "engine:", a, "app:", b)
for k, ov in OV.items():
    s = m.scenario(ov); G = g[k]
    rough_key = lambda x: x["roughLabel"] if k != "nomix" else x["roughLabel"].replace(" 100.0%", "")
    for view, gk, n in (("cheapest", "topOverall", 5), ("conc", "topConc", 3), ("rough", "topRough", 3), ("infeasible", "topInf", 3)):
        rows = m.optimise(s, view=view, top=n)
        for i, (e, a) in enumerate(zip(rows, G[gk])):
            if "cost" in a: cmp(f"{k}/{view}#{i} cost", e["cost"], a["cost"]); cmp(f"{k}/{view}#{i} conc", e["concCost"], a["conc"]); cmp(f"{k}/{view}#{i} rough", e["roughCost"], a["rough"])
            cmp(f"{k}/{view}#{i} concF", e["concLabel"], a["concF"]); cmp(f"{k}/{view}#{i} roughF", rough_key(e), a["roughF"])
            cmp(f"{k}/{view}#{i} status", e["status"], a["status"])
            if view == "infeasible": cmp(f"{k}/{view}#{i} penalty", e["penalty"], a["penalty"])
            dd = [d for d in e["classes"]]
            for d, ad in zip(dd, a["details"]):
                if ad["st"] in ("skipped", "excluded"): continue
                cmp(f"{k}/{view}#{i} {d['id']} status", d["status"], ad["st"])
                for f1, f2 in (("totalDm", "tot"), ("concDm", "c"), ("roughDm", "r"), ("greenAf", "g"), ("cost", "cost")):
                    if ad[f2] is None or (isinstance(ad[f2], float) and math.isinf(ad[f2])): continue
                    cmp(f"{k}/{view}#{i} {d['id']} {f1}", d[f1], ad[f2])
        if len(rows) != min(n, len(G[gk])): fails += 1; print("  COUNT", k, view, len(rows), len(G[gk]))
    cls = m.build_classes(s)
    for c, a in zip(cls, G["classes"]):
        for f in ("dmi", "me", "cp"): cmp(f"{k} class {c['id']} {f}", c[f], a[f])
    print(k, "checked")
# sensitivity
sens = m.sensitivity(m.scenario())
for row, txt in zip(sens, g["base"]["sens"]):
    now = row["now"]; exp = f"{now[0]:.2f}" if now else "Fail"
    if (now and exp not in txt) or row["signal"].split(" ")[0] not in txt: fails += 1; print("  SENS", row, txt)
print("sensitivity checked")
# herd
h = m.herd(m.scenario())
cmp("herd feed label", h["feed"]["label"], g["herd"]["label"])
for y, a in zip(h["years"], g["herd"]["years"]):
    for f1, f2 in (("herdEnd", "end"), ("adultDoes", "adult"), ("kidsBorn", "born"), ("malesSold", "sold"), ("grainTAf", "gAf"), ("roughTAf", "rAf"), ("costRs", "cost"), ("cpT", "cp")):
        cmp(f"herd y{y['year']} {f1}", y[f1], a[f2], 1e-6)
    cmp(f"herd y{y['year']} meGcal (app shows /1000)", y["meGcal"] / 1000, a["me"], 1e-6)
    cmp(f"herd y{y['year']} stagesOver", y["stagesOverDmiCap"], a["over"], 0)
    for name, t in y["ingredientTAf"].items():
        pass
print("herd checked")
st = m.herd_run(m.scenario({"herd": {"startMode": "stable"}}))
for y, a in zip(st["years"], g["herdStable"]):
    cmp(f"stable y end", y["end"]["total"], a["end"], 1e-6); cmp("stable born", y["born"], a["born"], 1e-6)
print("stable herd checked")
gb = m.grow_vs_buy(m.scenario(), h)
print("GB engine:", [(x["roughage"], round(x["marketRsKgAf"], 2), round(x["ownVariableRsKgAf"], 2), x["breakEvenTAfPerYear"] and round(x["breakEvenTAfPerYear"]), x["firstYearGrowingPays"], round(x["ownFullCostFinalYear"], 2)) for x in gb])
print("GB app:   ", g["gb"]["sum"])
print("herd cost app:", g["herdCost"][:3])
sc = m.herd_stage_costs(m.scenario(), h, 1)
print("herd stage engine y1:", [(x["stage"], round(x["heads"]), x["rsPerHeadDay"] and round(x["rsPerHeadDay"], 2)) for x in sc[:4]])
print("TOTAL MISMATCHES:", fails)
