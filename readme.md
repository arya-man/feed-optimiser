# Mesha Feed Optimizer — Handoff README with NRC Excel Usage Instructions

This README is intended for a new ChatGPT chat or developer with **no memory of the original conversation**. It assumes the user will attach the NRC workbook again, usually named something like `NRC.xlsx`. Therefore this handoff does **not** embed exact NRC requirement values. Instead, it explains exactly **how to extract and use the NRC workbook** and how to reconstruct the optimizer calculations and functionality.

The UI can be redesigned freely. The important requirement is to preserve the **functionality, calculations, constraints, and interpretation** described here.

---

## 1. Project Goal

Build a static, Netlify-deployable **HTML + CSS + JavaScript** app called **Mesha Feed Optimizer**.

The app optimizes goat feeding systems for ration, crop, and procurement decisions.

The core question is:

> What combinations of concentrate ingredients and roughage / green-feed crops can satisfy NRC crude protein, metabolisable energy, DMI, green-feed-cap, and ration-rule constraints at the lowest cost?

The optimizer evaluates a universal production system:

```text
Candidate system = one common concentrate formula + one common roughage formula
```

The same concentrate formula and same roughage formula are used across all selected animal classes. The amount fed changes by class according to the class rules.

---

## 2. Required Input Files in a New Chat

In the new chat, the user should attach:

```text
NRC.xlsx
```

The app should parse this workbook to obtain the animal nutrient requirements. Do **not** hard-code NRC row values if the workbook is attached. Instead, extract rows from the workbook using the sheet names, columns, and filters below.

Optional source/reference file if available:

```text
VGOAT_INGREDIENT_NUTRITION_README.md
```

This ingredient README is useful for explaining the dry-matter basis convention, but the app can be rebuilt without it because the ingredient defaults are listed in this handoff.

---

## 3. NRC Workbook Sheets to Use

The NRC workbook contains many sheets. For this goat optimizer, the required sheets are:

```text
Mature Does
Growing Kids (Intact Males)
```

If exact sheet names are not found, search case-insensitively for:

```text
Mature Does
Growing Kids
Intact Males
```

Do not use sheep sheets. Do not use Mature Bucks for the current version.

---

## 4. NRC Workbook Column Mapping

The first row in each relevant sheet is the header row.

Normalize headers by trimming whitespace and matching case-insensitively.

### 4.1 Mature Does Sheet Columns

Use these columns from `Mature Does`:

```text
Type
Stage
Phase
Kid/Production Class
Body Weight kg
Milk Yield kg/d
Body Weight Gain g/d
Energy Concentration in Diet Mcal/kg
Daily Dry Matter Intake kg
ME Mcal/d
CP @20% UIP g/d
Ca g/d
P g/d
Vitamin A RE/d        optional display only
Vitamin E IU/d        optional display only
```

Only the following fields are required for the optimizer:

```text
type
stage
phase
kidClass
bw
milk
adg
energyConc
dmi
me
cp20
ca
p
```

Mapping:

```text
type       = Type
stage      = Stage
phase      = Phase
kidClass   = Kid/Production Class
bw         = Body Weight kg
milk       = Milk Yield kg/d
adg        = Body Weight Gain g/d
energyConc = Energy Concentration in Diet Mcal/kg
dmi        = Daily Dry Matter Intake kg
me         = ME Mcal/d
cp20       = CP @20% UIP g/d
ca         = Ca g/d
p          = P g/d
```

### 4.2 Growing Kids (Intact Males) Sheet Columns

Use these columns from `Growing Kids (Intact Males)`:

```text
Type
Body Weight kg
Body Weight Gain g/d
Energy Concentration in Diet Mcal/kg
Daily Dry Matter Intake kg
ME Mcal/d
CP @20% UIP g/d
Ca g/d
P g/d
Vitamin A RE/d        optional display only
Vitamin E IU/d        optional display only
```

Required mapping:

```text
type       = Type
bw         = Body Weight kg
adg        = Body Weight Gain g/d
energyConc = Energy Concentration in Diet Mcal/kg
dmi        = Daily Dry Matter Intake kg
me         = ME Mcal/d
cp20       = CP @20% UIP g/d
ca         = Ca g/d
p          = P g/d
```

---

## 5. NRC Rows to Extract

### 5.1 Mature Does: Base Assumptions

For mature females, use:

```text
Type = Nondairy
Body Weight kg = 50
CP column = CP @20% UIP g/d
```

Extract these requirement rows:

#### Maintenance

```text
Sheet: Mature Does
Type = Nondairy
Stage = Maintenance
Body Weight kg = 50
```

Save as:

```text
DATA.mature.maintenance
```

#### Breeding

```text
Sheet: Mature Does
Type = Nondairy
Stage = Breeding
Body Weight kg = 50
```

Save as:

```text
DATA.mature.breeding
```

#### Early Gestation Twins

```text
Sheet: Mature Does
Type = Nondairy
Stage = Gestation
Phase = Early
Kid/Production Class = Twin kids
Body Weight kg = 50
```

Save as:

```text
DATA.mature.earlyGestationTwins
```

#### Late Gestation Twins

```text
Sheet: Mature Does
Type = Nondairy
Stage = Gestation
Phase = Late
Kid/Production Class = Twin kids
Body Weight kg = 50
```

Save as:

```text
DATA.mature.lateGestationTwins
```

### 5.2 Lactation Rows

For lactation, extract the three 50 kg nondairy early-lactation rows:

```text
Sheet: Mature Does
Type = Nondairy
Stage = Lactation
Phase = Early
Body Weight kg = 50
Kid/Production Class in:
  Single kid
  Twin kids
  Three or more kids
```

Save all three rows as:

```text
DATA.lactationRows = [singleKidRow, twinKidRow, threeOrMoreKidsRow]
```

The current default lactation method is:

```text
NRC twin row near 1.5 kg milk/day
```

Implementation:

```text
Default lactation row = row where Kid/Production Class = Twin kids
```

Other lactation modes:

```text
closestMilk:
  choose the row in DATA.lactationRows whose Milk Yield kg/d is closest to the user milk target.

milkEstimate:
  interpolate/extrapolate across DATA.lactationRows sorted by Milk Yield kg/d.
```

Default milk target:

```text
1.5 kg/day
```

### 5.3 Growing Males

For growing males, use:

```text
Sheet: Growing Kids (Intact Males)
Body Weight kg in [15, 20, 25, 30, 35, 40]
Type selected by user:
  Dairy
  Boer
  Indigenous Local
```

Default grower type:

```text
Indigenous Local
```

Extract **all rows** from `Growing Kids (Intact Males)` into:

```text
DATA.growerRows
```

Each row should have at least:

```text
type
bw
adg
energyConc
dmi
me
cp20
ca
p
```

When building selected grower classes, for each body weight:

```text
15, 20, 25, 30, 35, 40 kg
```

filter:

```text
row.type = selected grower type
row.bw = target body weight
row.adg <= 250
```

Default ADG selection mode:

```text
strict:
  choose ADG 250 row if available
  else choose ADG 200 row if available
  else choose highest available ADG <= 250
```

Optional auto-fallback mode:

```text
autoFallback:
  choose the highest ADG <= 250 that is theoretically feasible inside allowed DMI and the fixed grower C:R ratio.
```

---

## 6. Data Object Shape After Parsing NRC

After reading the NRC workbook, build a JavaScript object shaped like this:

```js
const DATA = {
  mature: {
    maintenance: { type, stage, phase, kidClass, bw, milk, adg, dmi, me, cp20, energyConc, ca, p },
    breeding: { ... },
    earlyGestationTwins: { ... },
    lateGestationTwins: { ... }
  },
  lactationRows: [
    { type, stage, phase, kidClass, bw, milk, adg, dmi, me, cp20, energyConc, ca, p },
    ...
  ],
  growerRows: [
    { type, bw, adg, dmi, me, cp20, energyConc, ca, p },
    ...
  ],
  defaultIngredients: [...],
  defaults: {...}
};
```

Do not require exact NRC values in the handoff if `NRC.xlsx` is attached. Fill these values from the workbook at runtime or during build.

---

## 7. Ingredient Defaults

These are not pulled from the NRC workbook. They should be initialized directly in the app and remain editable.

All CP and ME values are on dry matter basis. Prices are as-fed.

| Ingredient | Category | Green? | DM % | CP % DM | ME kcal/kg DM | INR/kg as-fed |
|---|---|---:|---:|---:|---:|---:|
| Maize | concentrate | no | 90 | 9 | 3200 | 23 |
| Soya DOC | concentrate | no | 90 | 47 | 3300 | 68 |
| GN DOC | concentrate | no | 90 | 48 | 2900 | 52 |
| Masoor Bhusa | roughage | no | 90 | 5.5 | 1220 | 17 |
| Groundnut Hay | roughage | no | 90 | 12 | 1900 | 20 |
| Hedge Lucerne | roughage | no | 90 | 18 | 1500 | 13 |
| Alfalfa | roughage | no | 90 | 18 | 1900 | 15 |
| Maize Silage | roughage | yes | 25 | 8 | 2200 | 6 |

For every ingredient, also include editable:

```text
active = true
min = 0%
max = 100%
```

---

## 8. Default Scenario Settings

Use these defaults:

```js
const defaults = {
  roughageMode: 'mixAllowed',
  growerType: 'Indigenous Local',
  growerMode: 'strict',
  milkTarget: 1.5,
  lactationMode: 'twinRow',
  concStep: 5,
  roughStep: 5,
  dmiRelaxPct: 10,
  greenMaxKg: 2.5,
  sensitivityPct: 15,
  rules: {
    maintConcG: 250,
    breedConcG: 350,
    gestConcG: 600,
    lactConcRatio: 60,
    growerConcRatio: 80
  },
  weights: {
    maintenance: 1,
    breeding: 1,
    earlyGestation: 1,
    lateGestation: 1,
    lactation: 1,
    grower15: 1,
    grower20: 1,
    grower25: 1,
    grower30: 1,
    grower35: 1,
    grower40: 1
  }
};
```

---

## 9. Formula Step Rule

All concentrate and roughage formulas must use:

```text
0%, 5%, 10%, 15%, ... 100%
```

Each formula must total exactly:

```text
100%
```

This applies to:

```text
Cheapest overall ranking
Cheapest concentrate ranking
Cheapest roughage ranking
Lock roughage builder
Lock concentrate builder
Lock both builder
Closest infeasible scans
```

Do not output 1% formulas like:

```text
Maize 73% + GN DOC 27%
```

Only output farm-practical formulas like:

```text
Maize 75% + GN DOC 25%
Alfalfa 40% + Maize Silage 60%
```

---

## 10. Core Nutrition and Cost Calculations

### 10.1 Ingredient Basis

```text
DM fraction = DM % / 100
CP g/kg DM = CP % DM × 10
ME Mcal/kg DM = ME kcal/kg DM ÷ 1000
Cost INR/kg DM = INR/kg as-fed ÷ DM fraction
```

Example:

```text
Maize Silage price = ₹6/kg as-fed
DM = 25% = 0.25
Cost per kg DM = 6 ÷ 0.25 = ₹24/kg DM
```

### 10.2 Mix Properties

For formula fractions on DM basis:

```text
mix.cp = Σ(fraction × ingredient.cp × 10)             // g CP/kg DM
mix.me = Σ(fraction × ingredient.me / 1000)          // Mcal/kg DM
mix.cost = Σ(fraction × ingredient.price / ingredient.dm)
mix.effDm = 1 ÷ Σ(fraction ÷ ingredient.dm)
```

For display, formula percentages are DM percentages.

Optional as-fed formula display:

```text
asFedDenom = Σ(fraction ÷ ingredient.dm)
asFedFraction = (fraction ÷ ingredient.dm) ÷ asFedDenom
```

---

## 11. Animal Class Construction

Build these mature classes:

```text
maintenance
breeding
earlyGestation
lateGestation
lactation
```

Build these grower classes:

```text
grower15
grower20
grower25
grower30
grower35
grower40
```

For each class, use:

```text
dmi = NRC Daily Dry Matter Intake kg
me = NRC ME Mcal/d
cp = NRC CP @20% UIP g/d
ca = NRC Ca g/d
p = NRC P g/d
```

Minerals are currently optional display only. They are not hard constraints.

---

## 12. Ration Rules

### 12.1 Mature Fixed Concentrate Classes

For these classes:

```text
maintenance
breeding
earlyGestation
lateGestation
```

Use exact concentrate as-fed amounts:

```text
maintenance = 250 g/day
breeding = 350 g/day
early gestation = 600 g/day
late gestation = 600 g/day
```

Calculation:

```text
concDM = fixedConcentrateAsFedKg × concentrateMix.effDm
cpFromConc = concDM × concentrateMix.cp
meFromConc = concDM × concentrateMix.me

needRoughCp = max(0, classCP - cpFromConc) ÷ roughageMix.cp
needRoughMe = max(0, classME - meFromConc) ÷ roughageMix.me

roughDM = max(needRoughCp, needRoughMe)
totalDM = concDM + roughDM
```

### 12.2 Lactation Fixed Ratio

For lactation:

```text
Concentrate : Roughage = 60 : 40 on DM basis
```

### 12.3 Grower Fixed Ratio

For growing males:

```text
Concentrate : Roughage = 80 : 20 on DM basis
```

### 12.4 Fixed Ratio Calculation

Let:

```text
a = concentrate share of diet DM
```

For lactation:

```text
a = 0.60
```

For growers:

```text
a = 0.80
```

Diet density:

```text
dietCP = a × conc.cp + (1-a) × rough.cp
dietME = a × conc.me + (1-a) × rough.me
```

Diet amount needed:

```text
needByCP = classCP ÷ dietCP
needByME = classME ÷ dietME
totalDM = max(needByCP, needByME)
```

Split:

```text
concDM = a × totalDM
roughDM = (1-a) × totalDM
```

---

## 13. DMI Relaxation

DMI relaxation default:

```text
10%
```

Applies to both mature and grower classes.

```text
allowedDMI = NRC DMI × (1 + DMI relaxation % / 100)
```

Class status:

```text
Strict pass:
  totalDM ≤ NRC DMI

Relaxed pass:
  NRC DMI < totalDM ≤ allowedDMI

Fail:
  totalDM > allowedDMI
```

---

## 14. Green Feed Cap

Maize silage is marked as green feed.

Default:

```text
max green feed = 2.5 kg as-fed/head/day
```

The system must satisfy:

```text
greenFeedAsFed ≤ greenMaxKg
```

This is separate from DMI relaxation.

Green feed as-fed calculation:

```text
greenAsFed = Σ(green feed DM in roughage mix ÷ green feed DM fraction)
```

Example:

```text
roughDM = 0.40 kg
maize silage share of roughage DM = 50%
maize silage DM = 25%

greenAsFed = 0.40 × 0.50 ÷ 0.25 = 0.80 kg as-fed
```

---

## 15. Candidate Status

Every animal class receives one of:

```text
strict
relaxed
fail
skipped
```

Candidate system status:

```text
fail:
  any selected class fails

relaxed:
  no selected class fails, but at least one selected class is relaxed

strict:
  all selected classes are strict
```

Zero-head-count classes are skipped.

---

## 16. Candidate Cost Aggregation

For each class:

```text
classConcCost = concDM × concMix.cost
classRoughCost = roughDM × roughMix.cost
classTotalCost = classConcCost + classRoughCost
```

Weighted average by head count:

```text
avgConcCost = Σ(classConcCost × classWeight) ÷ Σ(classWeight)
avgRoughCost = Σ(classRoughCost × classWeight) ÷ Σ(classWeight)
avgTotalCost = Σ(classTotalCost × classWeight) ÷ Σ(classWeight)
```

The ranked table must show:

```text
Conc ₹/head
Rough ₹/head
Total ₹/head
```

---

## 17. Candidate Generation

At 5% steps:

```text
units = 100 / 5 = 20
```

Generate all nonnegative integer partitions of 20 units across `n` active/allowed ingredients.

For each partition:

```text
fraction = unit / 20
```

Reject formulas that violate ingredient min/max inclusion.

For current default ingredients:

```text
3 concentrates → C(22,2) = 231 formulas
5 roughages → C(24,4) = 10,626 formulas
Full scan ≈ 2.45 million systems
```

Because this can be heavy:

```text
Do not autorun optimization on page load.
Use a manual Run Optimization button.
```

---

## 18. Ranking Views

### 18.1 Cheapest Overall

Scan all 5%-step concentrate formulas and all 5%-step roughage formulas.

Keep feasible systems.

Sort by:

```text
avgTotalCost ascending
```

### 18.2 Cheapest Concentrate Spend

Scan all full systems.

Keep feasible systems.

Sort by:

```text
avgConcCost ascending
```

Tie-break by total cost.

### 18.3 Cheapest Roughage Spend

Scan all full systems.

Keep feasible systems.

Sort by:

```text
avgRoughCost ascending
```

Tie-break by total cost.

### 18.4 Lock Roughage → Optimize Concentrate

User edits roughage builder.

Validate:

```text
roughage builder total = 100%
every value is multiple of 5%
values respect min/max inclusion
```

Then:

```text
fixed roughage mix = builder mix
scan all 5% concentrate formulas
keep feasible systems
sort by avgTotalCost
```

### 18.5 Lock Concentrate → Optimize Roughage

User edits concentrate builder.

Validate:

```text
concentrate builder total = 100%
every value is multiple of 5%
values respect min/max inclusion
```

Then:

```text
fixed concentrate mix = builder mix
scan all 5% roughage formulas
keep feasible systems
sort by avgTotalCost
```

### 18.6 Lock Both → Evaluate Formula

User edits both builders.

Validate both.

Evaluate exactly one system:

```text
fixed concentrate mix
fixed roughage mix
```

Do not optimize.

Return:

```text
pass / relaxed pass / fail
conc ₹/head
rough ₹/head
total ₹/head
class-level statuses
failure reasons
```

### 18.7 Closest Infeasible Systems

Scan all systems.

Keep infeasible systems.

Sort by failure penalty.

A reasonable penalty:

```text
+10 per failing class
+100 × amount over allowed DMI ratio
+20 × amount over strict DMI ratio
+30 × green feed excess
```

Lower penalty means closer to feasible.

---

## 19. Smart Ranking Filters

Generate filters dynamically from active + allowed feeds.

Sections:

```text
Concentrates
Roughages / green feeds
```

For each feed:

```text
Require feed
Exclude feed
```

Examples:

```text
Require GN DOC
Exclude Soya DOC
Require Maize Silage
Exclude Masoor Bhusa
```

Require and exclude for the same feed must be mutually exclusive.

Filter logic:

```text
Require feed:
  formula must contain feed > 0%

Exclude feed:
  formula must contain feed = 0%
```

If a feed is inactive or unchecked from Allowed Feeds, its ranking filter disappears.

---

## 20. Formula Builders

The Ranked Systems screen has two builders:

```text
Concentrate combo builder
Roughage combo builder
```

Each builder shows active + allowed feeds.

Each feed gets a percentage input.

Rules:

```text
Each value must be multiple of 5%
Total must equal 100%
```

Builder visibility:

| Ranking view | Builder used |
|---|---|
| Cheapest overall | none |
| Cheapest concentrate spend | none |
| Cheapest roughage spend | none |
| Lock roughage → optimize concentrate | roughage builder only |
| Lock concentrate → optimize roughage | concentrate builder only |
| Lock both → evaluate formula | both builders |
| Closest infeasible systems | none |

If invalid, show a builder issue row in the ranked table.

---

## 21. Feasibility Diagnostics

### 21.1 Fixed Ratio Classes

For fixed ratio classes:

```text
requiredCPDensity = classCP ÷ allowedDMI
requiredMEDensity = classME ÷ allowedDMI
```

Theoretical maximum:

```text
maxDietCP = ratio × maxConcentrateCP + (1-ratio) × maxRoughageCP
maxDietME = ratio × maxConcentrateME + (1-ratio) × maxRoughageME
```

Labels:

```text
Protein density blocker
Energy density blocker
Protein + energy density blocker
```

### 21.2 Fixed Concentrate Classes

For fixed-concentrate classes:

```text
concDM = exact concentrate as-fed × max effective concentrate DM
remainingDMI = allowedDMI - concDM

maxPossibleCP = concDM × maxConcCP + remainingDMI × maxRoughCP
maxPossibleME = concDM × maxConcME + remainingDMI × maxRoughME
```

Labels:

```text
Protein capacity blocker
Energy capacity blocker
Protein + energy capacity blocker
```

---

## 22. CSV Export

Export CSV should include:

### 22.1 Class Ration Details

```text
Animal class
Req CP g
Sup CP g
Req ME Mcal
Sup ME Mcal
NRC DMI kg
Allowed DMI kg
Diet DM kg
DMI use %
Conc kg AF
Rough kg AF
Green kg AF
Cost INR/day
Status
```

### 22.2 Ingredient Usage

```text
Ingredient
Category
kg AF/day
tonnes/year
INR/day
```

### 22.3 Ranked Production Systems

```text
Rank
Option
Mode
Roughage
Concentrate
Conc INR/head/day
Rough INR/head/day
Total INR/head/day
Status
Worst strict DMI %
Worst relaxed DMI %
Pass/fail summary
Remarks
```

---

## 23. Optional HiGHS LP Benchmark

The existing app includes HiGHS as local WASM:

```text
vendor/highs/highs.js
vendor/highs/highs.wasm
```

This is optional for reconstruction but useful.

It solves a class-specific lower-bound LP.

It is **not** the recommended universal production formula.

It answers:

```text
How cheap could the ration be if each class had a separate optimized feed allocation?
```

Universal formula cost should be greater than or equal to this lower bound.

---

## 24. UI Behaviour Requirements

### 24.1 Page Load

Do not run optimization automatically.

On first load:

```text
Status = Ready. Click Run Optimization.
Results empty or placeholder message.
```

### 24.2 Run Optimization

When user clicks Run:

```text
Disable button
Change label to Optimizing…
Run scan
Populate results
Re-enable button
```

### 24.3 Reset

Reset restores defaults but does not auto-run.

### 24.4 Mobile Navigation

Use off-canvas sidebar opened by a Screens button.

Do not use cramped horizontal tabs on mobile.

---

## 25. Validation Checklist

Test after reconstruction:

1. NRC workbook is parsed from attached `NRC.xlsx`.
2. Mature rows are extracted using filters above.
3. Lactation rows are extracted from Nondairy / Lactation / Early / 50 kg rows.
4. Grower rows are extracted from `Growing Kids (Intact Males)`.
5. App loads without auto-running optimization.
6. Buttons are clickable immediately.
7. Run Optimization populates ranked systems.
8. All formulas shown are multiples of 5%.
9. Cheapest Overall sorts by total ₹/head.
10. Cheapest Concentrate sorts by concentrate ₹/head.
11. Cheapest Roughage sorts by roughage ₹/head.
12. Lock Roughage validates 100% total and optimizes concentrate.
13. Lock Concentrate validates 100% total and optimizes roughage.
14. Lock Both evaluates exact formula.
15. Smart filters update when Allowed Feeds changes.
16. Maize silage green cap is enforced.
17. DMI relaxation applies to mature and grower classes.
18. Feasibility diagnostics say protein/energy blocker, not generic density blocker.
19. CSV export works.
20. HiGHS benchmark loads if included.

---

## 26. Current Target State Summary

Rebuild to this functional target:

```text
Mesha Feed Optimizer
Static HTML/JS app for Netlify
NRC.xlsx attached and parsed for requirements
All formulas locked to 5% increments
Manual Run Optimization only
Real sidebar screens
Mobile off-canvas sidebar
Smart concentrate and roughage filters
Ranking views:
  cheapest overall
  cheapest concentrate spend
  cheapest roughage spend
  lock roughage optimize concentrate
  lock concentrate optimize roughage
  lock both evaluate
  closest infeasible
Displays:
  conc ₹/head
  rough ₹/head
  total ₹/head
  DMI pressure
  pass/fail summary
  specific protein/energy blockers
Constraints:
  CP ≥ requirement
  ME ≥ requirement
  DMI ≤ relaxed cap
  green feed ≤ green cap
  fixed mature concentrate grams
  fixed lactation/grower C:R ratios
```

The most important next technical improvement is:

```text
Move optimization to a Web Worker
```

because full 5% enumeration can be heavy on mobile and narrow devices.
