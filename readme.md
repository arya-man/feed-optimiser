# Mesha Feed Optimiser

The goat feed model now lives in two places:

- **`claude-project/`**: the Claude Project version, for asking questions in plain words from the Claude app (mobile included). **This is where the model is written down.**
  - `SETUP.md`: how to create the project and use it day to day
  - `PROJECT_INSTRUCTIONS.md`: paste into the project's Instructions box
  - `MODEL.md`: every rule, assumption, default and the reason behind it
  - `mesha_engine.py` + `mesha_data.json`: the calculator and the baseline levers and NRC data
  - `nrc_goats_reference.csv`, `nrc_goat_assumptions.csv`: the full goat NRC tables
  - `OPEN_QUESTIONS.md`: reasons that still need the owner's answer
  - `dev/`: scripts that re-check the engine against the web app
- **`index.html`**: the original static web app. The engine is tested against it (`claude-project/dev/`), and the two gave identical results on 30 Nov 2026.

The previous version of this readme, a rebuild guide for the web app, is in git history (commit `af50736`). On 1 Dec 2026 the owner confirmed early gestation at 400 g and bucks at 1 per 150 does; see `claude-project/OPEN_QUESTIONS.md`.
