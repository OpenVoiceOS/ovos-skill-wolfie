# Voice commands
<!-- agent-hint
covers: the search intent, the refused phrases and one sentence form for each language
source: ovos_skill_wolfie/locale/, ovos_skill_wolfie/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: docs/answers.md
-->

This page tells you what to say to reach Wolfram Alpha, and which sentences the skill refuses. The lists before [Languages](#languages) are for en-US.

## Name Wolfram Alpha to use the search intent

The search intent `search_wolfie` sends the `{query}` part of your sentence to Wolfram Alpha. The en-US sentence forms are these. `(a|b)` is a choice, and `[a]` is optional.

<!-- check: intent en-US -->
```text
ask (wolfram|the wolfram|wolfram alpha|the wolfram alpha|the wolf|wolfie) [about] {query}
tell (wolfram|the wolfram|wolfram alpha|the wolfram alpha|the wolf|wolfie) [about] {query}
query (wolfram|the wolfram|wolfram alpha|the wolfram alpha|the wolf|wolfie) [about|for] {query}
search (wolfram|the wolfram|wolfram alpha|the wolfram alpha|the wolf|wolfie) for {query}
search [for] {query} (on|with|using|in) (wolfram|the wolfram|wolfram alpha|the wolfram alpha|the wolf|wolfie)
look up {query} (on|with|using|in) (wolfram|the wolfram|wolfram alpha|the wolfram alpha|the wolf|wolfie)
what does (wolfram|the wolfram|wolfram alpha|the wolfram alpha|the wolf|wolfie) say about {query}
according to (wolfram|the wolfram|wolfram alpha|the wolfram alpha|the wolf|wolfie) {query}
```

When the skill has no answer, it says `the wolf does not know the answer`.

The intent matches only a sentence that has one of these names:

<!-- check: required en-US -->
`wolfram`, `wolframalpha`, `wolf ram`, `wolfie`, `the wolf`, `wolfram's`, `wolfie's`.

The intent does not match a sentence that has one of these phrases:

<!-- check: blacklist en-US -->
`can you`, `install`, `is it`, `skills`.

For example, `ask wolfram what time is it in Tokyo` does not reach the search intent. Say `ask wolfram what is the time in Tokyo`.

A bare pronoun is not a question. The skill registers these words as values that must not fill `{query}`:

<!-- check: query en-US -->
`he`, `she`, `they`, `it`, `him`, `her`, `them`, `this`, `that`.

## Ask a general question

You can ask a question without a name. Two examples are `how tall is Mount Everest` and `how many inches in a meter`. See [How the skill answers](answers.md) for the stage that brings the question to the skill.

As a fallback, the skill refuses a sentence that has one of these words or phrases:

<!-- check: help en-US -->
`install`, `skills`, `what can you do`, `help`.

As a common query skill, it refuses a sentence that has one of these phrases:

<!-- check: ignore en-US -->
`can you install`, `install skills`, `install this skill`, `your skills`.

## Languages

The table gives one sentence form of the search intent for each language. Put your question in the place of `{query}`. Each language has more forms in its `search_wolfie.intent` file under [`ovos_skill_wolfie/locale/`](../ovos_skill_wolfie/locale). Each language also has its own refused phrases.

| Language | Sentence form |
| :--- | :--- |
| pt-PT | `pergunta ao lobo {query}` |
| pt-BR | `pergunte ao lobo sobre {query}` |
| es-CO | `pregúntale al lobo {query}` |
| fr-FR | `demande à Wolfram Alpha {query}` |
| it-IT | `chiedi al lupo di {query}` |
| de-DE | `frage den Wolf nach {query}` |
| nl-NL | `vraag de wolf over {query}` |
| da-DK | `spørg ulven {query}` |
| kab | `steqsi awtul ɣef {query}` |
| hi-IN | not supported |
| bn-IN | not supported |
| mwr | not supported |
| ca-ES | `pregunta al llop sobre {query}` |
| en-US | `ask the wolf about {query}` |
| es-ES | `pregúntale al lobo {query}` |
| eu-ES | `galdetu otsoari {query}` |
| fa-IR | `به گرگ بگو {query}` |
| gl-ES | `pregúntalle ao lobo {query}` |
| pl-PL | `zapytaj wilka o {query}` |
| ru-RU | `спроси волка о {query}` |
| sv-SE | `fråga vargen om {query}` |

Some ca-ES and sv-SE refused phrases also match ordinary requests, for example a ca-ES request with the word `és`. See [issue 183](https://github.com/OpenVoiceOS/ovos-skill-wolfie/issues/183).

A language other than English needs a [translation plugin](settings.md#languages-other-than-english).

---
[← Prev](index.md) · [Home](index.md) · [Next →](answers.md)
