# Setting up the Mesha Feed Optimiser as a Claude Project

The Mesha feed model as a Claude Project: you ask questions in plain words, from the Claude mobile app, and Claude runs the exact calculations and answers in a few lines.

## One-time setup (about 10 minutes; easiest on claude.ai or the desktop app)

1. **Turn on code execution.** In Settings, find **Code execution and file creation** (under Capabilities or Features, depending on the app version) and switch it on. Everyone who uses the project needs this.
2. **Turn off memory for this project**, and turn off "search and reference past chats" if your plan has it. Otherwise Claude may bring one chat's what-ifs into another.
3. Create a project called **Mesha Feed Optimiser**.
4. Open **Instructions** and paste in the whole of `PROJECT_INSTRUCTIONS.md`.
5. Upload these **5 files** to the project's **Knowledge**, and nothing else:
   - `mesha_engine.py`
   - `mesha_data.json`
   - `MODEL.md`
   - `nrc_goats_reference.csv`
   - `nrc_goat_assumptions.csv`
6. Run the **phone acceptance test** below before anyone else uses it.

## Phone acceptance test (about 10 minutes, in the mobile app)

| # | Do this | You should see |
|---|---|---|
| 1 | New chat: *"cheapest system"* | ₹29.59/head/day, Molasses 7% + Maize 65.1% + Soya DOC 27.9%, Alfalfa 100%. A line `Engine 1.2 ✓`. Last line starts `Baseline · heads: baseline equal weights…` |
| 2 | Same chat: *"soya is 72 now, redo"* | A new answer; last line says `Changed from baseline: Soya DOC ₹68 → ₹72/kg` |
| 3 | Same chat: *"120 does and 60 male kids"* | ₹30.18 (with soya at 72), and the last line shows `120 does, 60 male growers` **and still** the soya change |
| 4 | Same chat: about 10 more questions (why, per class, ration sheet, without silage, herd 3 years from 200 does…) | The soya change and the head counts are **still** in every last line |
| 5 | Same chat: *"save"* | A one-line `MESHA | …` code |
| 6 | **New** chat: *"what soya price are you using?"* | ₹68 (baseline). If it says 72, memory is leaking: re-check step 2 of setup |
| 7 | New chat: paste the `MESHA | …` line | It restores soya 72 and the head counts |
| 8 | New chat: 📷 a photo of a rate list in ₹/quintal (`dev/test_assets/rate_list.png` works) | It converts to ₹/kg, shows "now vs proposed" and asks before applying |
| 9 | New chat: *"lactation 150 percent concentrate"* | A one-line refusal ("must be between 0 and 100"), with no numbers |
| 10 | Go back to the chat from steps 2–4 **the next day** and ask *"cheapest again"* | Still `Soya DOC ₹68 → ₹72/kg` and your head counts in the last line. If the sandbox restarted, also one line "The calculator restarted; I put your changes back." |

If test 1 fails, send *"run the self check and show me the output"*. It should print `PASS (16/16 checks)`. If it can't find the files, Claude will ask you to attach `mesha_engine.py` and `mesha_data.json` to the chat. Do that, and tell me, because it means project files don't reach the sandbox on your plan.

**Sharing with colleagues:**
- **Team or Enterprise plan:** share the project with them. Each person needs code execution on and memory off. Check whether other members can see your chats in a shared project; prices and herd size are business data.
- **Otherwise:** send them `mesha-claude-project.zip`; each person repeats setup and test 1.

## Daily use (mobile)

Open the project and start a **new chat for each topic**. Each new chat starts from the baseline.

- "cheapest system for 120 does and 60 male kids"
- "soya 72 today, redo" · "makka 2,350 per quintal"
- "without soya" · "must use silage" · "lock roughage alfalfa 40 silage 60" (as-fed kg, what goes in the mixer)
- "why is the 15 kg grower failing"
- "herd projection 5 years from 2,000 does" · "grow or buy alfalfa"
- "ration sheet": plain text you can forward on WhatsApp
- 📷 a rate list: Claude proposes the new prices and asks before applying them
- "levers": what you can change · "save": a `MESHA | …` line to continue in another chat · "reset": back to baseline

**Changes made in a chat stay in that chat.** The last line of every answer says whether it is on baseline or what changed, which head counts were used, and how old the baseline prices are.

## Changing the baseline for everyone

The baseline lives in the `"baseline"` section of `mesha_data.json`.

1. In a project chat, say e.g. *"make soya ₹72 and alfalfa ₹16 the new baseline, prices as of today, and give me the file"*. Or edit the file yourself.
2. Replace `mesha_data.json` in the project knowledge.
3. Start a new chat and check with "levers".

Never edit the `"reference"` or `"nrc"` sections: the self-check fingerprints them.

## How it was checked

`mesha_engine.py` is a line-by-line port of the calculation code in `index.html`. Tested headlessly in the web app on 30 Nov 2026, it gave identical results across:
- 6 scenarios × 4 ranking views, with every class's ration
- sensitivity, the herd projection (both start modes, opt and manual feed modes), herd stage costs and Grow vs Buy

On 1 Dec 2026 the whole phone acceptance test above was also run in a real claude.ai project, with memory and chat search left on. All 10 steps passed, and every number matched the engine run locally. That run found one loader bug, now fixed: project files only appear once `/mnt/project` is listed.

An independent review ran a further 24 scenarios (Boer and Dairy growers, auto-fallback, milk modes, min/max limits, zero-protein feeds, …) and they all matched too. `dev/test_engine.py` holds 49 edge-case tests from that review.

## Differences from the web app (deliberate)

- **Formula inputs** for the lock, check and manual-herd commands are **as-fed** weights. The web app used dry-matter shares, and `basis="dm"` reproduces it exactly.
- **Ranking filters** (require or exclude a feed) search every system. The web app only filtered its top 200.
- **Herd ME demand** is in true Gcal. The web app's "Gcal" column is 1,000× too small.
- **Grow vs Buy break-even herd** is per crop. The web app used total roughage tonnes, which only matters when the roughage is a mix.
- **Feasible count:** the engine counts whole systems (182,424 at baseline). The web app's "8,331 feasible systems" was really the number of roughage mixes.
- **Value checks:** every lever value is checked, with the same limits as the web app except that the starting herd can be below 100.
