# Mesha Feed Optimiser: the model

This file explains the rules and assumptions of the Mesha goat feed model, and why each one was chosen.
The numbers come from `mesha_engine.py`, which reads `mesha_data.json`. The engine was checked against the Mesha web app (`index.html`, 30 Nov 2026) and matched it exactly on every scenario tested.

Each assumption has a **Why** line:
- **[recorded]**: the reason is written down in the app's notes.
- **[inferred]**: the reason is clear from how the rule works.
- **[owner confirmed]**: the owner confirmed the value on 1 Dec 2026, but not always the reason.
- **[owner to confirm]**: the reason was never written down. Say so plainly if asked, and don't make one up.

---

## 1. What the model answers

> Which concentrate formula and which roughage formula feed every animal class's protein (CP) and energy (ME) needs, within its intake limit, at the lowest cost?

- **One farm system** is **one concentrate mix and one roughage mix** used for every class. Only the *amount* fed changes by class.
  - Why [inferred]: a farm mixes one concentrate and one roughage batch. A separate formula for each class isn't practical.
- **Cost** is ₹ per head per day, averaged over the head counts entered for each class.
  - **The baseline head count is 1 per class**: 5 doe stages and 6 male-grower weights. A baseline ₹/head/day is therefore an equal-weight average over 11 classes, **not** a farm average.
  - The owner has no stage-wise counts (many animals were recently sold), so the baseline stays at 1 per class [owner confirmed]. Ask for the herd in each chat.
  - Real head counts change the cost and can change the cheapest formula. Give them with `heads_for` (§11).
    - 120 does spread over the cycle plus 60 growers: ₹29.51, same mix.
    - 120 does all on maintenance plus 60 growers at 25 kg: ₹21.84, and a different mix that includes silage.
- **Basis:** CP and ME are per kg of dry matter (DM). Prices are per kg **as-fed**. Cost per kg DM = price ÷ DM fraction.

## 2. Ingredients (baseline)

| Ingredient | Type | DM % | CP % of DM | ME kcal/kg DM | ₹/kg as-fed | Note |
|---|---|---:|---:|---:|---:|---|
| Maize | concentrate | 90 | 9 | 3200 | 23 | DM set to 90% "per current assumption" |
| Soya DOC | concentrate | 90 | 47 | 3300 | 68 | |
| GN DOC | concentrate | 90 | 48 | 2900 | 52 | CP and ME were the owner's own figures |
| Molasses | concentrate (pinned) | 75 | 4 | 2200 | 19 | Always 7% of the concentrate as-fed (see §4) |
| Rice Polish | concentrate (pinned, off) | 90 | 12 | 2900 | 24 | 4% of the concentrate when switched on |
| Masoor Bhusa | roughage | 90 | 5.5 | 1220 | 17 | |
| Groundnut Hay | roughage | 90 | 12 | 1900 | 20 | Owner-supplied values |
| Hedge Lucerne | roughage | 90 | 18 | 1500 | 13 | Owner-supplied values |
| Alfalfa | roughage | 90 | 18 | 1900 | 15 | Owner-supplied values |
| Maize Silage | roughage, **green** | 25 | 8 | 2200 | 6 | Limited by the green-feed cap |

- Every ingredient also has `active` (true), `min` (0%) and `max` (100%) inclusion limits.
- Reference-only minerals (not used in any calculation):
  - Molasses: Ca 0.8%, P 0.08% of DM
  - Rice polish: fat 16%, Ca 0.07%, P 1.3% of DM

**Why:** the values come from the owner's earlier work and the VGOAT ingredient notes [recorded]. The owner keeps these prices as the baseline for now [owner confirmed, 1 Dec 2026]. Update them in a chat from a rate list or photo, or make new ones the baseline (SETUP.md).

## 3. Animal classes and NRC requirements

Requirements come from NRC (2007) goat tables:
- **DMI**: daily dry-matter intake limit, kg
- **ME**: Mcal/day
- **CP**: the "CP @ 20% UIP" column, g/day

| Class | NRC row used | DMI kg | ME Mcal | CP g |
|---|---|---:|---:|---:|
| Doe: maintenance | Nondairy, 50 kg, maintenance | 0.99 | 1.90 | 71 |
| Doe: breeding | Nondairy, 50 kg, breeding | 1.09 | 2.09 | 79 |
| Doe: early gestation | Nondairy, 50 kg, early gestation, twins | 1.25 | 2.40 | 124 |
| Doe: late gestation | Nondairy, 50 kg, late gestation, twins | 1.34 | 3.21 | 183 |
| Doe: early lactation | Nondairy, 50 kg, twins, 1.51 kg milk/day | 1.54 | 2.94 | 202 |
| Male growers 15–40 kg | Growing kids (intact males), Indigenous Local | see below | | |

**Growers:** for each of 15, 20, 25, 30, 35 and 40 kg, the model uses the NRC row at 250 g/day gain (ADG). If there is no 250 row it uses 200, and otherwise the highest gain at or below 250.
- With Indigenous Local, 15 kg has no 250 row, so it uses **200 g/day**. The other weights use **250 g/day**.
- Lever `growerAdgMode = "autoFallback"`: instead picks the highest gain that the active feeds could theoretically supply within the allowed intake.

**Lactation lever** (`lactationMode`):
- `twinRow` (default): the twin row, 1.51 kg milk/day.
- `closestMilk`: the NRC row closest to `milkTarget`.
- `milkEstimate`: interpolates between, or extrapolates beyond, the single (0.9 kg), twin (1.51 kg) and triplet (1.96 kg) rows.

**Why:**
- 50 kg nondairy does, twins, 20% UIP and Indigenous Local growers: the owner's chosen herd profile [recorded].
- Sheep tables and mature bucks are not used in the optimiser [recorded].
- Ca and P are shown but are not constraints [recorded].

`nrc_goats_reference.csv` holds the full goat NRC tables (all weights, dairy and Boer types, bucks, doelings) for questions outside the baseline. `nrc_goat_assumptions.csv` holds NRC's own definitions, e.g. "Boer = 50% or more Boer breeding".

## 4. Ration rules (how much is fed)

| Class | Rule | Baseline |
|---|---|---|
| Maintenance | fixed concentrate, as-fed | 250 g/day |
| Breeding | fixed concentrate | 350 g/day |
| Early gestation | fixed concentrate | **400 g/day** [owner confirmed]. The old readme's 600 g was wrong. |
| Late gestation | fixed concentrate | 600 g/day |
| Early lactation | fixed concentrate : roughage ratio, on DM | 60 : 40 |
| Male growers | fixed ratio | 80 : 20 |

**Fixed-concentrate classes:**
1. Feed the set concentrate amount.
2. Roughage DM = the larger of (CP still needed ÷ roughage CP) and (ME still needed ÷ roughage ME).
3. Total DM = concentrate DM + roughage DM.

**Fixed-ratio classes:**
1. Diet density = ratio × concentrate + (1 − ratio) × roughage, for both CP and ME.
2. Total DM = the larger of (CP needed ÷ diet CP) and (ME needed ÷ diet ME).

The model always meets **both** CP and ME. The one that sets the amount is reported as "limiting".

**Why:**
- Fixed grams for does match how does are fed on the farm: a set scoop of concentrate with roughage making up the rest [inferred].
- 60:40 and 80:20 are the owner's ration rules [owner to confirm the reasoning].

**Molasses and rice polish (concentrate mode `compound`, the default):**
- Molasses is always **7% of the concentrate as-fed** (70 g per kg).
- Rice polish (lever `ricePolish`, off by default) is **4%** when on.
- The other concentrates share the remaining 93% (or 89%).
- When someone says "maize 70, soya 30", that means **as-fed weights** of the **non-pinned part**, so the result reads "Molasses 7.0% + Maize 65.1% + Soya DOC 27.9%" as-fed.
  - Roughage percentages are also as-fed: "alfalfa 40, silage 60" means 40 kg alfalfa to 60 kg silage.
  - The web app's builders used dry-matter shares instead; `basis="dm"` reproduces them exactly.
  - Molasses and rice polish can't be listed, because they're added automatically.
- Mode `grains` drops molasses and rice polish and uses **one single** concentrate ingredient.
- Why: molasses is compulsory in the compound feed [recorded]. The reason for exactly 7% and 4% is [owner to confirm].

**Explore mode** (`optMode = "explore"`):
- Maintenance, breeding and early gestation drop their fixed grams. The model then finds the cheapest concentrate amount from 0 g up (a small linear program per class).
- Late gestation stays fixed by default (`exploreFree.lateGestation = false`). Lactation and growers always keep their ratios.
- Why late gestation stays fixed: [owner to confirm].

## 5. Limits (pass / fail)

- **Intake:**
  - **strict pass**: total DM ≤ NRC DMI
  - **relaxed pass**: total DM ≤ NRC DMI × (1 + `dmiRelaxPct`), with `dmiRelaxPct` = 10% by default, for does and growers alike
  - **fail**: anything above that
  - Why [inferred]: NRC intake figures are averages, so 10% headroom avoids rejecting otherwise practical diets.
- **Green feed:** green feed as-fed (maize silage) ≤ `greenMaxKg`, **2.5 kg per head per day**. Going over is a fail.
  - Why [inferred]: the practical limit of wet silage per goat per day. Confirm the exact figure with the owner.
- **A system's status** is the worst status of any class that has heads. Classes with 0 heads are skipped.
- **Formula steps:** every formula moves in **5% steps** and adds to 100%.
  - Why [recorded]: farm-practical formulas, e.g. no "73% maize".

## 6. Searching and ranking

- With the baseline feeds the model checks every system:
  - concentrates: 3 free feeds at 5% steps = **231**
  - roughages: 5 feeds = **10,626**
  - total: **2,454,606** systems, in about 0.5 s
- **Views:**
  - `cheapest`: total ₹/head/day
  - `conc`: concentrate spend, ties broken by total
  - `rough`: roughage spend, ties broken by total
  - `infeasible`: closest failing systems, by penalty
- **Penalty:** 10 per failing class + 100 × fraction over the allowed DMI + 20 × fraction over the NRC DMI + 30 × kg of green feed over the cap.
- **Filters:** `require` and `exclude` ingredient ids.
  - The engine filters **all** systems. The web app only filtered its top 200, so it could miss valid answers.
- **Locks:**
  - `lock_roughage`: fix the roughage mix, find the best concentrate
  - `lock_concentrate`: fix the concentrate mix, find the best roughage (always searches mixed roughage)
  - `evaluate`: check one exact pair
- `roughageMode = "noMix"` allows single roughages only.
- **Counting:** the web app's status line said "8,331 feasible systems". That is actually the number of *roughage mixes* that have at least one passing concentrate. The engine counts whole systems: **182,424** pass at baseline.

**Baseline answer** (used by the self-check):
- **₹29.59/head/day**, relaxed pass
- Concentrate: Molasses 7.0% + Maize 65.1% + Soya DOC 27.9%
- Roughage: Alfalfa 100%
- Male growers at 15, 20 and 25 kg use the DMI allowance

Facts worth knowing:
- **No system passes without Soya DOC.** The 15–20 kg growers run out of intake.
- In grains mode the best is Soya DOC alone with alfalfa, at ₹49.28.
- Explore mode gives ₹28.68.

## 7. Other analyses

- **Diagnose:** names classes that no mix of the active feeds could satisfy even in theory, as a protein or energy *density* blocker (ratio classes) or *capacity* blocker (fixed-grams classes).
- **Sensitivity** (`sensitivityPct`, 15%): for each roughage on its own, the best cost now, with its price 15% higher, and with its ME 15% lower.
  - Labels: "Robust candidate", "Needs relaxed DMI", "ME-sensitive / risky", "Not feasible on its own".
- **LP benchmark:** each class gets its own cheapest mix. This is a lower bound, not a practical formula. Baseline: ₹25.38, against ₹29.59 for the single farm system.
- **Usage:** kg as-fed per ingredient per day for the entered head counts, and tonnes per year.
- **Cost per class:** kg as-fed of concentrate and roughage, ₹ concentrate, ₹ roughage and ₹ total per head per day.

## 8. Herd projection

A day-by-day simulation of the herd:

**Doe cycle** (months):
- flushing 1 → early gestation 3 → late gestation 2 → lactation 1.5 → rest 0.5
- a year is 365 days, so one month = 365/12 days

**Kidding and kids:**
- **80% of does conceive** per cycle. The rest are held **open** on a maintenance ration until the next flushing. Nobody is culled.
- Litter size 1.7 kids, 50% male.
- Weaning at 2 months and 10 kg. Kids feed only on milk until weaning, so they need no feed.

**After weaning:**
- **Males** grow at 200 g/day to **40 kg** and are sold [owner confirmed: the farm sells its males]. They are fed the 80:20 grower ratio, using NRC rows interpolated by weight in 5 kg bands.
- **Females (doelings)** are all kept. They grow at 100 g/day, are fed **50:50**, and join the breeding herd at **10 months**.
  - Because every female is kept, the herd compounds: about **1.8× per year**.
  - Baseline: 10,000 does become 27,182 head after year 1 and **268,836 after year 5**.

**Bucks:**
- Bought in, **1 per 150 does** [owner confirmed]. Older versions of the web app and readme said 1 per 25.
  - At 1 per 25, the year-5 feed bill rises by about 2%.
- Fed 350 g concentrate, using the NRC 50 kg prebreeding buck row.

**Feeding stages:** flushing uses the breeding ration; rest and open does use the maintenance ration.

**Losses:** pre-weaning, post-weaning and adult losses are all 0% by default. They are annual rates.

**This is an upper bound.** With no culling, no sale of females and no deaths, the herd compounds fast:
- 100 does → 2,688 head after 5 years
- the baseline 10,000 does → 2.69 lakh head, with a year-5 feed bill of about ₹139 crore

Every herd answer carries this caveat. Claude asks for the real starting herd before projecting. The owner confirmed that males are sold and females are kept. Culling, female sales and deaths can be added in a chat as levers (losses %), but none is assumed.

**Start mode:**
- `does`: start with X does spread evenly across the cycle
- `stable`: X total head at the long-run herd mix

**Feed system for the herd** (`feedMode`):
- `auto` (default): maize + the cheapest protein meal per kg CP (here GN DOC), with the maize share set in 5% steps to aim for **18% CP** in the concentrate. The roughage is the cheapest per Mcal unless `autoRoughage` names one.
  - Baseline: Alfalfa + Molasses 7.0% + Maize 69.7% + GN DOC 23.3%.
- `opt`: the best optimiser systems that contain maize (`optPick` chooses one of the top 15).
- `manual`: formulas set with `manualConc` and `manualRough`, entered as as-fed shares. (The web app used dry-matter shares, and the engine matches it exactly with dry-matter input.)
- The herd planner **always includes maize** [recorded].

**Outputs per year:**
- herd size, growth, adult does, kids born, males sold
- ME (Gcal) and CP (tonnes) demand
- grain and roughage tonnes as-fed and per ingredient
- feed cost
- the number of stages over the DMI cap

**Correction:** the web app's "ME demand Gcal" column is 1,000× too small (it is really thousands of Gcal). The engine reports true Gcal.

**Related outputs:**
- `herd_stage_costs`: ₹/head/day per stage
- `herd_compare_roughages`: the same year fed each single roughage
- `heads_from_herd`: a year's average heads converted into optimiser head counts. Doelings, bucks and suckling kids are not included.

## 9. Grow vs Buy (roughage)

For each roughage in the herd's feed system:

- **Market price** = price + transport.
- **Own variable cost** (₹/kg as-fed) = (cultivation + lease per ha) ÷ (yield t/ha × (1 − loss) × 1000).
- **Own full cost** = variable cost + fixed cost ÷ (tonnes needed × 1000).
- **Break-even tonnage** = fixed cost ÷ (market price − variable cost).
- The output also gives the first year in which growing is cheaper than buying, and the buy-price crossover.

| Crop | Yield t/ha | Cultivation ₹/ha | Lease ₹/ha | Loss | Fixed ₹ | Default |
|---|---:|---:|---:|---:|---:|---|
| Maize silage | 48 | 60,000 | 40,000 | 10% | 3,00,000 | can grow |
| Hedge lucerne | 17 | 80,000 | 40,000 | 8% | 1,00,000 | can grow |
| Alfalfa | 17 | 90,000 | 40,000 | 8% | 1,00,000 | can grow |
| Groundnut hay | 2.2 | – | – | 10% | – | buy only |
| Masoor bhusa | 2.2 | – | – | 10% | – | buy only |

**These cost and yield figures are placeholders [recorded; owner confirmed on 1 Dec 2026 to keep them for now].** Say so every time they are used, and offer to use the user's own figures.

Baseline result (alfalfa):
- market ₹15.00, own variable ₹8.31/kg
- break-even 15 t/year; growing pays from year 1

## 10. Levers (exact names)

Change these through `m.apply({...})`. Every name **and value** is checked before anything is saved:
- Misspelt names, values outside the ranges below, and unknown options raise a one-line `LeverError`.
- Options are case-insensitive, and common short forms work, e.g. "explore", "boer", "nomix", "twin".

Limits that apply:
- herd years 1–10
- starting herd at least 1 (the web app's minimum was 100)
- sale weight more than 1 kg above weaning weight
- breeding age after weaning
- percentages 0–100
- `formulaStepPct` one of 5, 10, 20, 25 or 50

**Engine-only levers:** `molassesPct`, `ricePolishPct`, `growerMaxAdg` and `formulaStepPct` don't exist in the web app, so there is no web-app result to check them against. They are tested at their defaults only.

- `ingredients.<id>.price | dm | cp | me | active | min | max | green | name | category`
  - ids: maize, soya_doc, gn_doc, molasses, rice_polish, masoor_bhusa, groundnut_hay, hedge_lucerne, alfalfa, maize_silage
  - a new id adds an ingredient; it needs name, category, dm, cp, me, price
  - **Search limit:** the search is capped at 5 million systems, and a 6th roughage or 4th free concentrate goes over it. Switch one off to make room, e.g. replace bhusa with oats.
- `settings.`
  - roughageMode (mixAllowed / noMix)
  - concMode (compound / grains)
  - ricePolish (true / false)
  - molassesPct, ricePolishPct
  - optMode (fixed / explore)
  - exploreFree.{maintenance, breeding, earlyGestation, lateGestation}
  - growerType (Dairy / Boer / Indigenous Local)
  - growerAdgMode (strict / autoFallback)
  - growerMaxAdg
  - lactationMode (twinRow / closestMilk / milkEstimate)
  - milkTarget
  - dmiRelaxPct, greenMaxKg, sensitivityPct, formulaStepPct
- `rules.`
  - maintConcG, breedConcG, earlyGestConcG, lateGestConcG (grams as-fed)
  - lactConcPct, growerConcPct (% concentrate on DM)
- `heads.<classId>` and `classesIncluded.<classId>`
  - classIds: maintenance, breeding, earlyGestation, lateGestation, lactation, grower15, grower20, grower25, grower30, grower35, grower40
- `herd.`
  - startHeads, startMode (does / stable), years
  - flushM, earlyM, lateM, lactM, restM
  - kidSuccessPct, litter, maleSharePct
  - weanM, weanKg, saleKg, maleAdg, doelAdg, matureM
  - preWeanLossPct, postWeanLossPct, adultLossPct
  - doesPerBuck, doelConcPct, buckConcG
  - feedMode (auto / opt / manual), autoTargetCpPct, autoRoughage, optPick, manualConc, manualRough
- `growVsBuy.<cropId>.`
  - buyOnly, yieldT, cult, lease, lossPct, fixed, transport

## 11. Head counts and chat state

- **`heads_for(does=N, growers=M, **stages)`** builds the full 11-class table, and any class not given is 0.
  - **Does** are spread over stages by the 8-month doe cycle: breeding 1, early gestation 3, late gestation 2, lactation 1.5, maintenance 0.5 months.
  - **Growers** are spread evenly over 15–40 kg, because each 5 kg band takes the same number of days at a constant gain.
  - Named stages are added on top, e.g. `heads_for(lactation=40)`.
- **Chat state:** this chat's changes live in a file in the sandbox (`/tmp/mesha/chat_state.json`) and are read back by `m.load()` on every code run.
  - A new chat has a new sandbox, so it starts from baseline.
  - `m.footer(s)` writes the closing line: baseline or the list of changes, the head counts used, and the date of the baseline prices.

## 12. Known limits

- Minerals (Ca, P), vitamins, fibre (NDF), fat and anti-nutritional factors are **not** constraints.
- Formulas can't go below 5% steps, and min/max limits are DM shares.
- The herd model has no culling, no seasonality, no price changes over time and no mortality by default.
- All NRC figures are for the selected type and weights. Other weights or types need the reference table and are outside the engine. Say so.
