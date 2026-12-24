"""Compare the README and docs/ with the source files. Exit 1 on a difference.

    python3 docs/check_examples.py

Standard library only. It reads the source and locale files and runs nothing.
"""
import ast
import itertools
import json
import re
import sys
import tomllib
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "ovos_skill_wolfie"
LOCALE = SKILL / "locale"
README = (ROOT / "README.md").read_text(encoding="utf-8")
PAGES = {p.name: p.read_text(encoding="utf-8") for p in (ROOT / "docs").glob("*.md")}
SOURCE = (SKILL / "__init__.py").read_text(encoding="utf-8")
LEADERS = ["pt-PT", "pt-BR", "es-CO", "fr-FR", "it-IT", "de-DE", "nl-NL", "da-DK", "kab",
           "hi-IN", "bn-IN", "mwr"]
errors, checked = [], []


def check(what, expected, found):
    checked.append(what)
    if expected != found:
        errors.append(f"{what}\n  source: {expected}\n  page:   {found}")


def lines(lang, name):
    text = (LOCALE / lang / name).read_text(encoding="utf-8")
    return [line.strip() for line in text.splitlines() if line.strip() and not line.startswith("#")]


def expand(template):
    """Every sentence form of a template with (a|b) choices and [a] options."""
    template = re.sub(r"\[([^\]]*)\]", r"(\1|)", template)
    parts = re.split(r"\(([^()]*)\)", template)
    choices = [part.split("|") if i % 2 else [part] for i, part in enumerate(parts)]
    return {" ".join("".join(combo).split()) for combo in itertools.product(*choices)}


def words(text):
    text = unicodedata.normalize("NFD", text.lower())
    return " " + " ".join(re.sub(r"[^\w\s]", " ", "".join(
        c for c in text if unicodedata.category(c) != "Mn")).split()) + " "


def holds(sentence, phrases):
    return any(words(phrase) in words(sentence) for phrase in phrases)


def table(text, header):
    """The cells of each row of the table that starts with this header."""
    body = text.split(f"\n{header}\n")[1].split("\n\n")[0]
    return [[cell.strip(" `") for cell in row.strip("|").split("|")] for row in body.splitlines()[1:]]


# Values that the source holds: settings keys, priority, confidence, cache and GUI numbers.
tree = ast.parse(SOURCE)
settings, numbers = {}, {}
for node in ast.walk(tree):
    if isinstance(node, ast.Call) and ast.unparse(node.func) == "self.settings.get":
        default = ast.literal_eval(node.args[1]) if len(node.args) > 1 else None
        settings[node.args[0].value] = "none" if default is None else str(default)
    elif isinstance(node, ast.Call) and ast.unparse(node.func) == "fallback_handler":
        numbers["priority"] = str(node.keywords[0].value.value)
    elif isinstance(node, ast.keyword) and node.arg == "override_idle":
        numbers["idle"] = str(node.value.value)
    elif isinstance(node, ast.Assign) and ast.unparse(node.targets[0]) == "CACHE_SIZE":
        numbers["cache"] = str(node.value.value)
    elif isinstance(node, ast.Return) and ast.unparse(node).startswith("return (answer, "):
        numbers["confidence"] = str(node.value.elts[1].value)

for name, text in (("README.md", README), ("docs/settings.md", PAGES["settings.md"])):
    rows = table(text, "| Key | Default | Effect |")
    check(f"{name}: settings keys and defaults", settings, {row[0]: row[1] for row in rows})
block = re.search(r"```json\n(\{[^`]*cache_ttl[^`]*)```", PAGES["settings.md"]).group(1)
check("docs/settings.md: cache_ttl in the JSON block", settings["cache_ttl"], str(json.loads(block)["cache_ttl"]))

answers = PAGES["answers.md"]
for key, pattern in (("priority", r"priority `(\d+)`"), ("confidence", r"confidence of `([\d.]+)`"),
                     ("cache", r"last `(\d+)` questions"), ("idle", r"for `(\d+)` seconds")):
    check(f"docs/answers.md: {key}", [numbers[key]], re.findall(pattern, answers))
check("docs/settings.md: priority", [numbers["priority"]],
      re.findall(r"priority `(\d+)`", PAGES["settings.md"]))

project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
skill_id = next(iter(project["entry-points"]["ovos.plugin.skill"]))
check("docs/settings.md: settings.json path", True,
      f"~/.config/mycroft/skills/{skill_id}/settings.json" in PAGES["settings.md"])
check("README.md: settings.json path", True,
      f"~/.config/mycroft/skills/{skill_id}/settings.json" in README)

# The lists on the voice commands page.
voice = PAGES["voice-commands.md"]
block = re.search(r"<!-- check: intent en-US -->\n```text\n(.*?)\n```", voice, re.S).group(1)
check("docs/voice-commands.md: intent lines", lines("en-US", "search_wolfie.intent"), block.splitlines())
for mark, filename in (("required", "search_wolfie.required"), ("blacklist", "search_wolfie.blacklist"),
                       ("query", "query.blacklist"), ("help", "help.voc"), ("ignore", "ignore_query.voc")):
    listed = re.search(rf"<!-- check: {mark} en-US -->\n(.*)", voice).group(1)
    check(f"docs/voice-commands.md: {filename}", lines("en-US", filename), re.findall(r"`([^`]*)`", listed))

# The README sentences.
dialog = lines("en-US", "no_answer.dialog")[0]
forms = {form.lower() for line in lines("en-US", "search_wolfie.intent") for form in expand(line)}
examples = json.loads((LOCALE / "en-US" / "skill.json").read_text(encoding="utf-8"))["examples"]
for said, path, reply in table(README, "| You say | Path | It answers |"):
    named = holds(said, lines("en-US", "search_wolfie.required"))
    if path == "search intent":
        matched = any(re.fullmatch(re.escape(f).replace(re.escape("{query}"), ".+"), said.lower())
                      for f in forms)
        refused = holds(said, lines("en-US", "search_wolfie.blacklist"))
        check(f"README.md: '{said}' matches the intent", (True, True, False), (matched, named, refused))
        check(f"README.md: '{said}' dialog", True, f"`{dialog}" in reply)
    else:
        check(f"README.md: '{said}' is a skill.json example without a name", (True, False),
              (words(said) in [words(e) for e in examples], named))

# The languages table: every locale, leader languages first, each sentence form from its file.
shipped = sorted(p.name for p in LOCALE.iterdir() if p.is_dir())
rows = table(voice, "| Language | Sentence form |")
others = sorted(set(shipped) - set(LEADERS))
check("docs/voice-commands.md: languages and order", LEADERS + others, [row[0] for row in rows])
for lang, form in rows:
    if lang not in shipped:
        check(f"docs/voice-commands.md: {lang}", "not supported", form)
        continue
    known = {f for line in lines(lang, "search_wolfie.intent") for f in expand(line)}
    check(f"docs/voice-commands.md: {lang} form",
          (True, True, False),
          (form in known, holds(form, lines(lang, "search_wolfie.required")),
           holds(form, lines(lang, "search_wolfie.blacklist"))))
for form, lang in re.findall(r"`([^`]*\{query\})` \((\w\w-\w\w)\)", README):
    check(f"README.md: {lang} form", True,
          form in {f for line in lines(lang, "search_wolfie.intent") for f in expand(line)})

print(f"compared {len(checked)} items, {len(errors)} differences")
for error in errors:
    print(error)
sys.exit(1 if errors else 0)
