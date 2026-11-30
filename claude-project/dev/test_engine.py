"""Edge-case tests from the independent review. Run from claude-project/:  python3 dev/test_engine.py"""
import os
import sys
import tempfile

sys.path.insert(0, ".")
os.environ["MESHA_STATE"] = os.path.join(tempfile.mkdtemp(), "state.json")
import mesha_engine as m  # noqa: E402

fails = []


def check(name, cond):
    print(("ok   " if cond else "FAIL ") + name)
    if not cond:
        fails.append(name)


def raises(name, fn):
    try:
        fn()
    except m.LeverError as e:
        check(f"{name} -> {str(e)[:70]}", True)
        return
    except Exception as e:  # wrong exception type = cryptic error reached the user
        check(f"{name} raised {type(e).__name__}: {e}", False)
        return
    check(f"{name} should have raised", False)


# 1. state survives separate runs (simulated by reloading the module), and reset works
m.reset()
m.apply({"ingredients": {"soya_doc": {"price": 72}}})
m.apply({"rules": {"lactConcPct": 55}})
import importlib  # noqa: E402
m2 = importlib.reload(m)
globals()["m"] = m2
s = m2.load()
check("state kept across runs", s["ingredients"]["soya_doc"]["price"] == 72 and s["rules"]["lactConcPct"] == 55)
check("footer lists both changes", "Soya DOC ₹68 → ₹72/kg" in m2.footer(s) and "lactation conc % 60 → 55" in m2.footer(s))
raises("bad value is not saved", lambda: m2.apply({"rules": {"lactConcPct": 150}}))
check("state unchanged after rejected change", m2.load()["rules"]["lactConcPct"] == 55)
m2.reset()
check("reset -> Baseline footer", m2.footer(m2.load()).startswith("Baseline"))
m = m2

# 2. head counts
check("baseline footer warns equal weights", "equal weights" in m.footer(m.scenario()))
h = m.heads_for(does=120, growers=60)
check("heads_for zeroes nothing-given and sums", abs(sum(h.values()) - 180) < 0.1 and h["grower15"] == 10)
s = m.scenario({"heads": h})
check("footer shows 120 does, 60 growers", "120 does, 60 male growers" in m.footer(s))
r = m.optimise(s, top=1)[0]
check("real head mix changes the answer", abs(r["cost"] - 29.5872) > 0.01)

# 3. value validation
for path, ov in [("optMode Explore", {"settings": {"optMode": "Explore"}}), ("growerType boer", {"settings": {"growerType": "boer"}}),
                 ("lactationMode closest", {"settings": {"lactationMode": "closest"}}), ("roughageMode nomix", {"settings": {"roughageMode": "nomix"}})]:
    check(f"{path} normalised", m.scenario(ov)["settings"] != m.scenario()["settings"])
check("Explore really explores", abs(m.optimise(m.scenario({"settings": {"optMode": "Explore"}}), top=1)[0]["cost"] - 28.6819) < 1e-3)
raises("lactConcPct 150", lambda: m.scenario({"rules": {"lactConcPct": 150}}))
raises("herd years 0", lambda: m.scenario({"herd": {"years": 0}}))
raises("herd years 20", lambda: m.scenario({"herd": {"years": 20}}))
raises("startHeads 0", lambda: m.scenario({"herd": {"startHeads": 0}}))
raises("saleKg below weaning", lambda: m.scenario({"herd": {"saleKg": 8}}))
raises("formulaStepPct 0", lambda: m.scenario({"settings": {"formulaStepPct": 0}}))
raises("formulaStepPct 7", lambda: m.scenario({"settings": {"formulaStepPct": 7}}))
raises("category forage", lambda: m.scenario({"ingredients": {"oats": {"name": "Oats", "category": "forage", "dm": 90, "cp": 10, "me": 2000, "price": 20}}}))
raises("autoRoughage silage", lambda: m.scenario({"herd": {"autoRoughage": "silage"}}))
raises("unknown lever", lambda: m.scenario({"rules": {"lactRatio": 50}}))
raises("min above max", lambda: m.scenario({"ingredients": {"maize": {"min": 50, "max": 20}}}))
raises("growerType nonsense", lambda: m.scenario({"settings": {"growerType": "jamunapari"}}))

# scenario lines
ov = m.from_line("MESHA | settings.optMode=“explore” | ingredients.soya_doc.price=72\nthanks!")
check("from_line handles curly quotes + trailing text", ov == {"settings": {"optMode": "explore"}, "ingredients": {"soya_doc": {"price": 72}}})
raises("from_line garbage", lambda: m.from_line("MESHA | settings.optMode=explore"))
raises("from_line no prefix", lambda: m.from_line("soya=72"))
s = m.scenario({"ingredients": {"soya_doc": {"price": 72}}, "settings": {"growerType": "Boer"}})
check("scenario_line round trip", m.scenario(m.from_line(m.scenario_line(s))) == s)

# 4. zero heads / nothing feasible
z = m.scenario({"heads": m.heads_for()})
raises("evaluate with zero heads", lambda: m.evaluate(z, {"maize": 70, "soya_doc": 30}, {"alfalfa": 100}))
raises("lock_roughage with zero heads", lambda: m.lock_roughage(z, {"alfalfa": 100}))
raises("sensitivity with zero heads", lambda: m.sensitivity(z))
raises("optimise with zero heads", lambda: m.optimise(z))
check("no-soya returns [] (not a crash)", m.optimise(m.scenario(), exclude=["Soya DOC"]) == [])
check("closest infeasible still works", m.optimise(m.scenario(), view="infeasible", exclude=["soya_doc"], top=1)[0]["penalty"] > 0)

# 5. as-fed inputs, pinned feeds rejected, interpretation echoed
b = m.scenario()
lr = m.lock_roughage(b, {"alfalfa": 40, "maize_silage": 60}, top=1)[0]
check("as-fed roughage input shows back as 40/60", lr["roughLabel"] == "Alfalfa 40.0% + Maize Silage 60.0%")
check("interpretation echoed", "read as as-fed" in lr["interpreted"])
raises("molasses in builder", lambda: m.evaluate(b, {"maize": 70, "molasses": 30}, {"alfalfa": 100}))
raises("not 5% steps", lambda: m.evaluate(b, {"maize": 72, "soya_doc": 28}, {"alfalfa": 100}))
check("names accepted as ids", m.evaluate(b, {"Maize": 70, "Soya DOC": 30}, {"Alfalfa": 100})["status"] == "relaxed")
zc = m.scenario({"ingredients": {"masoor_bhusa": {"cp": 0}}})
check("zero-CP roughage card says cannot meet", "Cannot meet" in m.card(m.evaluate(zc, {"maize": 70, "soya_doc": 30}, {"masoor_bhusa": 100})))

# 6. size guard without enumerating
big = m.scenario({"ingredients": {"oats": {"name": "Oats hay", "category": "roughage", "dm": 90, "cp": 9, "me": 1800, "price": 12}}})
issues = m.validate(big)
check("6 roughages blocked with a clear message", any("too many" in i or "limit" in i for i in issues))
ok6 = m.scenario({"ingredients": {"oats": {"name": "Oats hay", "category": "roughage", "dm": 90, "cp": 9, "me": 1800, "price": 12},
                                  "masoor_bhusa": {"active": False}}})
check("swap a roughage for a new one works", len(m.optimise(ok6, top=1)) == 1)

# 8. herd
hh = m.herd(m.scenario({"herd": {"startHeads": 100}}))
check("herd caveat present", "Upper bound" in hh["caveat"])
check("100 does -> ~2,688 after 5 years", abs(hh["years"][-1]["herdEnd"] - 2688.36) < 1)
raises("manual mode without formulas", lambda: m.herd(m.scenario({"herd": {"feedMode": "manual"}})))
np_ = m.herd(m.scenario({"ingredients": {"soya_doc": {"active": False}, "gn_doc": {"active": False}}}))
check("auto mode warns when no protein meal", "WARNING" in np_["feed"]["note"])

# 9. sandbox reset mid-chat: the footer's restore line brings the changes back
import io, contextlib
m.apply({"ingredients": {"soya_doc": {"price": 72}}, "heads": m.heads_for(does=120, growers=60)})
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    f_before = m.footer(m.load())
rl = [l for l in buf.getvalue().splitlines() if "[restore line" in l]
check("footer prints a restore line", len(rl) == 1 and "MESHA |" in rl[0])
os.remove(m.STATE_FILE)                               # the sandbox was wiped
check("after wipe the chat is back on baseline", m.footer(m.load()).startswith("Baseline"))
s_r = m.apply_line(rl[0].split("] ", 1)[1])
check("restore line puts the changes back exactly", m.footer(m.load()) == f_before)
m.reset()

# self check
check("self_check PASS", m.self_check(verbose=False))

print(f"\n{len(fails)} failure(s)")
sys.exit(1 if fails else 0)
