# Settings
<!-- agent-hint
covers: the settings.json keys of the skill and the mycroft.conf keys that change its behavior
source: ovos_skill_wolfie/__init__.py, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/answers.md
-->

This page lists the keys that you can set for the skill.

## settings.json

The file is `~/.config/mycroft/skills/ovos-skill-wolfie.openvoiceos/settings.json`.

```json
{
  "appid": "YOUR-APPID",
  "cache_ttl": 300
}
```

| Key | Default | Effect |
| :--- | :--- | :--- |
| `appid` | none | Your Wolfram Alpha AppID, from <https://developer.wolframalpha.com/>. The skill reads it when it starts, so restart OpenVoiceOS after a change. |
| `cache_ttl` | `300` | The number of seconds that the skill keeps an answer for the same question. |

## mycroft.conf

The skill and its Wolfram Alpha engine read these keys, or the OpenVoiceOS pipeline reads them for this skill.

| Key | Effect |
| :--- | :--- |
| `intents.pipeline` | Add `ovos-common-query-pipeline-plugin` to the list, and install that package with `uv pip install --prerelease=allow ovos-common-query-pipeline-plugin`, to use the common query path. The flag is necessary because the stable release of the plugin does not accept `ovos-workshop` 9. The position in the list sets which stages run before it. |
| `skills.fallbacks.fallback_priorities` | A number for `ovos-skill-wolfie.openvoiceos` replaces the fallback priority `91`. |
| `system_unit` | `metric` (the default) or `imperial`. The unit system of the answers. |
| `location.coordinate` | The `latitude` and `longitude` that go with each answer request. |
| `language.translation_module` | The translation plugin for a language other than English. |

A prerelease of `ovos-core` also has `skills.fallbacks.poll_timeout`, the number of seconds that the fallback pipeline waits for a skill to say that it can answer. A slow connection can need a higher value.

## Languages other than English

Wolfram Alpha answers in English. For another language, the skill translates your question to English, and translates the answer back.

The default `language.translation_module` is `ovos-translate-plugin-server`. The skill package does not install it. Install it in the environment that runs OpenVoiceOS:

```bash
uv pip install --prerelease=allow ovos-translate-server-plugin
```

The flag is necessary because the stable release of the plugin does not accept `ovos-plugin-manager` 3.

This plugin sends the text to public translation servers, or to the server in its `host` key.

When the plugin is missing or the translation fails, the skill has no answer. The search intent then says that the wolf does not know the answer, in your language.

---
[← Prev](answers.md) · [Home](index.md)
