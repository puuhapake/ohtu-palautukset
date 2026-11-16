# Repository notes

- This repository is a collection of independent weekly exercises, not one installable project. Run `uv` commands from the exercise directory that contains the relevant `pyproject.toml` and `uv.lock`; Python exercises require Python 3.14 or newer.
- There is no root-level build, test, or lint command. Each exercise owns its dependencies and checks; use `uv sync` there before running tools if its environment is not set up.
- Pytest exercises: `viikko1/nhl-statistics`, `viikko1/riippuvuuksien-injektointi`, and `viikko2/nhl-reader`. Run all tests in one with `uv run pytest`; to focus, pass a test file (for example `uv run pytest tests/test_player_stats.py` in `viikko2/nhl-reader`). The week 1 exercises place tests in `src/tests/`.
- Robot Framework exercises are in `viikko3/hello-robot` and `viikko3/login`; run their suites with `uv run robot src/tests`. Login browser tests expect the Flask app on port 5001: start `uv run python src/index.py` in a separate terminal from `viikko3/login` before running the suite. Browser tests use Chromium; if its browser binary is unavailable, initialize it with `uv run rfbrowser init` in that exercise.
- `viikko2/nhl-reader` is the only checked-in exercise with a Pylint configuration (`.pylintrc`): it sets an 80-character line limit and ignores `src/tests`. There is no repository-wide formatter or CI workflow.
