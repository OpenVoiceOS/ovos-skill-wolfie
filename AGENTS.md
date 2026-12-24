# AGENTS.md

`ovos-skill-wolfie` is the Wolfram Alpha skill of OpenVoiceOS. It is a voice front end: `ovos-wolfram-alpha-plugin` does every request.

## Map

| Path | Content |
| :--- | :--- |
| `ovos_skill_wolfie/__init__.py` | `WolframAlphaSkill`: search intent, common query, fallback, answer cache, GUI |
| `ovos_skill_wolfie/locale/<lang>/` | `search_wolfie.intent`, `.required`, `.blacklist`, `.voc`, dialog and `skill.json` |
| `ovos_skill_wolfie/gui/` | the Qt5 page `wolf` and `logo.png` |
| `ovos_skill_wolfie/version.py` | the version, written by the release workflows |
| `test/unittests/` | tests with a mocked Wolfram Alpha engine |
| `test/end2end/` | ovoscope tests, golden and negative utterances |
| `docs/` | user documentation, and `check_examples.py` |

Entry point: group `ovos.plugin.skill`, name `ovos-skill-wolfie.openvoiceos`.

## Setup and tests

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e '.[test]' ovos-padatious
.venv/bin/pytest test/            # .github/workflows/build-tests.yml and coverage.yml
.venv/bin/pytest test/end2end/    # .github/workflows/ovoscope.yml, which also installs ovos-padatious
ruff check .                      # .github/workflows/lint.yml
python3 docs/check_examples.py    # the docs against the source
```

The end-to-end tests load a published intent model.

## Rules that tests and workflows enforce

- Each locale with an `.intent` file has `test/end2end/golden_utterances_<lang>.jsonl` (`test_golden_utterances.py`).
- Each locale has `search_wolfie.required`. Each intent line and each golden row holds one of its keywords (`test_required_keywords.py`).
- Each `ignore_query.voc` line has two words or more, and each locale has its cases in `test_ignore_query_voc.py`.

Rules for the en-US files and the run:

- Each en-US intent line has `{query}` and `wolfram` (`test_skill.py`).
- The en-US `query.blacklist` holds the bare pronouns (`test_skill.py`).
- Negative utterances reach no intent of the skill (`test_golden_utterances.py`).
- The routing rate of the end-to-end run is 0.65 or more (`ovoscope_min_routing_rate` in `pyproject.toml`).
- The `en-US` locale is necessary (`.github/workflows/skill-check.yml`).

## Docs

Change `docs/` and the README when you change a setting, a locale file of the search intent, the fallback priority or the confidence. Then run `python3 docs/check_examples.py`.
