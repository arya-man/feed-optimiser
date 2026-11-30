# Re-checking the engine after the web app changes

These files are for maintaining the project, not for uploading to Claude.

Run all of these from `claude-project/`:

1. Pull the data embedded in `index.html` into a JSON file:
   ```bash
   sed -n '/^const DATA = /p;/^DATA.herd = /p' ../index.html | sed 's/^const DATA = /globalThis.DATA = /' > /tmp/data.js && echo 'require("fs").writeFileSync("/tmp/data.json", JSON.stringify(DATA))' >> /tmp/data.js && node /tmp/data.js
   ```
2. Rebuild `mesha_data.json`. This overwrites the baseline, so redo any baseline edits made in Claude:
   ```bash
   python3 dev/build_data.py /tmp/data.json mesha_data.json
   ```
3. Record fresh reference results from the web app with headless Playwright (about 80 s):
   ```bash
   node dev/golden.js dev/golden.json
   ```
4. Compare the engine with the web app. It should print `TOTAL MISMATCHES: 0`. Needs numpy.
   ```bash
   python3 dev/parity.py dev/golden.json
   ```

5. Run the edge-case tests. They should print `0 failure(s)`:
   ```bash
   python3 dev/test_engine.py
   ```

If the web app's baseline answers change on purpose, update `EXPECTED` at the bottom of `mesha_engine.py` so `self_check()` stays meaningful. Then bump `ENGINE_VERSION`.

**After any change to `mesha_engine.py`**, update the engine sha in `PROJECT_INSTRUCTIONS.md`, since the loader checks it. Re-paste the instructions into the project and re-upload the engine. To get the new sha:
```bash
python3 -c "import hashlib;print(hashlib.sha256(open('mesha_engine.py','rb').read()).hexdigest()[:16])"
```
