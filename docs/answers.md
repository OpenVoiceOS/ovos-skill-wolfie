# How the skill answers
<!-- agent-hint
covers: the search intent, common query and fallback paths, the cache, the screen and the requests that leave the device
source: ovos_skill_wolfie/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: docs/settings.md
-->

This page tells you how a sentence reaches the skill, and what the skill does with it.

```mermaid
flowchart TD
    U[Sentence] --> N{Matches the search intent?}
    N -- yes --> S[Ask Wolfram Alpha]
    S --> A[Speak the answer, or say that the wolf does not know]
    N -- no, and no other stage takes it first --> C{Common query stage in the pipeline?}
    C -- yes, and this skill wins --> B[Speak the answer]
    C -- no, or no skill wins --> F{Fallback stage picks this skill?}
    F -- yes --> B
```

## Search intent

A sentence that [names Wolfram Alpha](voice-commands.md#name-wolfram-alpha-to-use-the-search-intent) matches `search_wolfie`. The skill speaks the answer. Without an answer, it says `the wolf does not know the answer`.

## Common query

The skill is a common query skill. When it has an answer, it offers the answer with a confidence of `0.8`. The [common query pipeline](https://github.com/OpenVoiceOS/ovos-common-query-pipeline-plugin) asks these skills only about a sentence that looks like a question. It compares their answers and picks one. This path works only when `ovos-common-query-pipeline-plugin` is [in the pipeline](settings.md#mycroftconf).

## Fallback

The skill has a fallback handler with priority `91`. A lower number runs first. Thus other fallback skills with a lower number get the sentence first.

Before the fallback pipeline picks a skill, it asks each fallback skill if it can answer. This skill then sends the sentence to Wolfram Alpha, unless the sentence has a [refused word](voice-commands.md#ask-a-general-question). It does this even when the pipeline picks a different skill in the end.

The pipeline waits a short time for the reply, 0.5 seconds by default. When Wolfram Alpha is slower, the pipeline does not pick this skill in that stage.

When the skill has no answer to that first question, the pipeline does not pick it, and the next fallback skill can get the sentence. After the pipeline picks this skill, no other skill gets the sentence. If the handler then has no answer, it says nothing.

## Cache

The skill keeps the last `64` questions with their answers, for `cache_ttl` seconds each. The three paths share this cache, so a repeat of a question in that time does not send a second answer request. The cache ignores the letter case and the spaces around the question. It keeps a "no answer" result. It does not keep a failed request.

## What leaves the device

The answer request goes to Wolfram Alpha. It has the question, your AppID, the unit system and the coordinates from `location.coordinate` in `mycroft.conf`.

After a fallback answer or a common query answer, the skill also asks Wolfram Alpha for the result image. It does this also when the device has no screen. The image request has the question, your AppID and the unit system. The skill does not send it when the temporary folder of the system already has the image for that question.

For a language other than English, the translation plugin gets the question and the answer. The [default plugin](settings.md#languages-other-than-english) sends them to a translation server.

## Screen

After a fallback answer or a common query answer, the skill sends the GUI page `wolf`. A GUI adapter draws the page. The value `wolfram_image` of the page is the result image from Wolfram Alpha for the question, which is a second request. When the skill gets no image path, the value is `logo.png`. The skill asks the GUI to keep the page for `45` seconds.

The search intent asks for the animation `wolfie.gif`. The package does not have this file, so no animation shows. See [issue 182](https://github.com/OpenVoiceOS/ovos-skill-wolfie/issues/182).

---
[← Prev](voice-commands.md) · [Home](index.md) · [Next →](settings.md)
