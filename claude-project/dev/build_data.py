"""Builds claude-project/mesha_data.json from the data embedded in index.html (extracted to data.json)."""
import json, sys, copy
src = json.load(open(sys.argv[1])); out = sys.argv[2]
ing = {}
for x in src["defaultIngredients"]:
    ing[x["id"]] = {"name": x["name"], "category": x["category"], "green": bool(x.get("isGreen")),
                    "dm": x["dm"], "cp": x["cp"], "me": x["me"], "price": x["price"],
                    "active": x["active"], "min": x["min"], "max": x["max"], "note": x.get("note", "")}
d = src["defaults"]
baseline = {
  "ingredients": ing,
  "settings": {
    "roughageMode": d["roughageMode"], "concMode": d["concMode"], "ricePolish": d["includeRicePolish"],
    "molassesPct": 7, "ricePolishPct": 4, "optMode": d["optMode"],
    "exploreFree": {"maintenance": True, "breeding": True, "earlyGestation": True, "lateGestation": False},
    "growerType": d["growerType"], "growerAdgMode": d["growerMode"], "growerMaxAdg": 250,
    "lactationMode": d["lactationMode"], "milkTarget": d["milkTarget"],
    "dmiRelaxPct": d["growerRelaxPct"], "greenMaxKg": d["greenMaxKg"], "sensitivityPct": d["sensitivityPct"],
    "formulaStepPct": 5},
  "rules": {"maintConcG": 250, "breedConcG": 350, "earlyGestConcG": 400, "lateGestConcG": 600,
            "lactConcPct": 60, "growerConcPct": 80},
  "classesIncluded": {k: True for k in d["weights"]},
  "heads": d["weights"],
  "herd": {"startHeads": 10000, "startMode": "does", "years": 5,
           "flushM": 1, "earlyM": 3, "lateM": 2, "lactM": 1.5, "restM": 0.5,
           "kidSuccessPct": 80, "litter": 1.7, "maleSharePct": 50,
           "weanM": 2, "weanKg": 10, "saleKg": 40, "maleAdg": 200, "doelAdg": 100, "matureM": 10,
           "preWeanLossPct": 0, "postWeanLossPct": 0, "adultLossPct": 0, "doesPerBuck": 150,
           "doelConcPct": 50, "buckConcG": 350,
           "feedMode": "auto", "autoTargetCpPct": 18, "autoRoughage": None,
           "optPick": 0, "manualConc": None, "manualRough": None},
  "growVsBuy": {
    "maize_silage": {"buyOnly": False, "yieldT": 48, "cult": 60000, "lease": 40000, "lossPct": 10, "fixed": 300000, "transport": 0},
    "hedge_lucerne": {"buyOnly": False, "yieldT": 17, "cult": 80000, "lease": 40000, "lossPct": 8, "fixed": 100000, "transport": 0},
    "alfalfa": {"buyOnly": False, "yieldT": 17, "cult": 90000, "lease": 40000, "lossPct": 8, "fixed": 100000, "transport": 0},
    "groundnut_hay": {"buyOnly": True, "yieldT": 2.2, "cult": 0, "lease": 0, "lossPct": 10, "fixed": 0, "transport": 0},
    "masoor_bhusa": {"buyOnly": True, "yieldT": 2.2, "cult": 0, "lease": 0, "lossPct": 10, "fixed": 0, "transport": 0},
    "_other": {"buyOnly": False, "yieldT": 10, "cult": 50000, "lease": 30000, "lossPct": 10, "fixed": 0, "transport": 0}}
}
nrc = {"mature": src["mature"], "lactationRows": src["lactationRows"], "growerRows": src["growerRows"],
       "herdMaleRows": src["herd"]["maleRows"], "herdDoelingRows": src["herd"]["doelingRows"], "buckRows": src["herd"]["buckRows"]}
json.dump({"dataVersion": "2026-11-30", "pricesAsOf": "unknown (taken from the web app 30 Nov 2026)", "baseline": baseline, "reference": copy.deepcopy(baseline), "nrc": nrc}, open(out, "w"), separators=(",", ":"))
print("ok", len(open(out).read()))
