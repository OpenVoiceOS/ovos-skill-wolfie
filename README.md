# ovos-skill-wolfie
<!-- agent-hint
covers: what the Wolfram Alpha skill does, how to install it, what to say and which settings it reads
source: ovos_skill_wolfie/__init__.py, ovos_skill_wolfie/locale/en-US/, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

[![PyPI](https://img.shields.io/pypi/v/ovos-skill-wolfie)](https://pypi.org/project/ovos-skill-wolfie/)
[![License](https://img.shields.io/badge/license-Apache%202.0-blue)](LICENSE)

This [OpenVoiceOS](https://openvoiceos.org) skill answers general questions with [Wolfram Alpha](https://www.wolframalpha.com/) and speaks the answer. It sends its requests through [ovos-wolfram-alpha-plugin](https://github.com/OpenVoiceOS/ovos-wolfram-alpha-plugin).

## Install

```bash
uv pip install --prerelease=allow ovos-skill-wolfie
```

Run it in the environment that runs OpenVoiceOS, then restart OpenVoiceOS. The `--prerelease=allow` flag is necessary because the stable release on PyPI does not have the behavior that these pages describe.

The skill needs:

- an internet connection
- a Wolfram Alpha AppID from <https://developer.wolframalpha.com/>
- a [translation plugin](docs/settings.md#languages-other-than-english), for a language other than English

Put the AppID in `~/.config/mycroft/skills/ovos-skill-wolfie.openvoiceos/settings.json`, then restart OpenVoiceOS:

```json
{
  "appid": "YOUR-APPID"
}
```

## What to say

| You say | Path | It answers |
| :--- | :--- | :--- |
| ask the wolf what is the speed of light | search intent | the Wolfram Alpha answer, or `the wolf does not know the answer` |
| according to wolfram how tall is everest | search intent | the Wolfram Alpha answer, or `the wolf does not know the answer` |
| look up the boiling point of ethanol on wolfram alpha | search intent | the Wolfram Alpha answer, or `the wolf does not know the answer` |
| what does wolfram alpha say about the population of japan | search intent | the Wolfram Alpha answer, or `the wolf does not know the answer` |
| how tall is Mount Everest | general question | the Wolfram Alpha answer, or nothing from this skill |
| how many inches in a meter | general question | the Wolfram Alpha answer, or nothing from this skill |

A general question reaches the skill as a [fallback or as a common query](docs/answers.md). The default `intents.pipeline` of `ovos-config` has the fallback stages and does not have the common query stage.

In other languages, you can say `demande à Wolfram Alpha {query}` (fr-FR), `frage den Wolf nach {query}` (de-DE) or `pergunta ao lobo {query}` (pt-PT). Put your question in the place of `{query}`. [Voice commands](docs/voice-commands.md#languages) lists every language.

## Settings

| Key | Default | Effect |
| :--- | :--- | :--- |
| `appid` | none | Your Wolfram Alpha AppID. The skill reads it when it starts. |
| `cache_ttl` | `300` | The number of seconds that the skill keeps an answer for the same question. |

Without an AppID, the search intent says `the wolf does not know the answer`, and general questions get no answer from this skill.

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Voice commands](docs/voice-commands.md) | the sentences that work, the phrases that the skill refuses, and the languages |
| [How the skill answers](docs/answers.md) | the three answer paths, the cache, the screen and what leaves the device |
| [Settings](docs/settings.md) | the keys of `settings.json` and of `mycroft.conf` |
| [Technical manual: fun and trivia skills](https://openvoiceos.github.io/beta-technical-manual/skill-examples-fun/) | this skill next to the other skills of its group |

## License

[Apache License 2.0](LICENSE).
