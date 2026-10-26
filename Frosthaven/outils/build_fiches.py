"""Turn the Gloomhaven Secretariat Frosthaven data into readable Markdown sheets.

Usage: python -I build_fiches.py <donnees-ghs dir> <output dir>
Writes scenarios.md and evenements.md.
"""
import glob
import json
import os
import re
import sys

PLACEHOLDER = re.compile(r"%([^%\s]+)%")


def lookup(labels, path):
    node = labels
    for part in path.split("."):
        if not isinstance(node, dict) or part not in node:
            return None
        node = node[part]
    if isinstance(node, dict):
        node = node.get("")
    return node if isinstance(node, str) else None


def _token(match, labels):
    body = match.group(1)
    name, _, arg = body.partition(":")
    if name == "data.section":
        return f"section {arg}"
    if name == "game.scenarioNumber":
        return f"scénario {arg}"
    if name.startswith("data.") and not arg:
        found = lookup(labels, name[5:])
        if found is not None:
            return resolve(found, labels)
    word = name.split(".")[-1]
    return f"{word} {arg}".strip()


def resolve(text, labels):
    text = PLACEHOLDER.sub(lambda m: _token(m, labels), text)
    text = re.sub(r"<br\s*/?>", "\n", text)
    text = re.sub(r"<[^>]+>", "", text)
    return text


def unlocked_by(scenarios):
    rev = {}
    for s in scenarios:
        for u in s.get("unlocks", []):
            rev.setdefault(u, []).append(s["index"])
    return rev


def _names(ids, labels):
    return ", ".join(lookup(labels, f"monster.{m}") or m for m in ids)


def _requirements(reqs):
    parts = []
    for r in reqs:
        bits = []
        for key, val in r.items():
            if isinstance(val, list):
                val = ", ".join(map(str, val))
            elif isinstance(val, dict):
                val = ", ".join(f"{k} {v}" for k, v in val.items())
            bits.append(f"{key}: {val}")
        parts.append(" ; ".join(bits))
    return " OU ".join(parts)


def _rewards(rew, labels):
    out = []
    for key, val in rew.items():
        if key == "valueMapping":
            continue
        if key == "custom":
            out.append(resolve(val, labels))
        elif isinstance(val, list):
            items = [", ".join(f"{k} {v}" for k, v in x.items()) if isinstance(x, dict) else str(x) for x in val]
            out.append(f"{key}: " + " | ".join(items))
        else:
            out.append(f"{key}: {val}")
    return " ; ".join(out)


def scenario_md(s, labels, rev):
    idx = s["index"]
    lines = [f"### {idx} · {s['name']}", ""]
    facts = []
    if s.get("complexity"):
        facts.append(f"Complexité : {s['complexity']}")
    if s.get("flowChartGroup"):
        facts.append(f"Arc : {s['flowChartGroup']}")
    if s.get("solo"):
        facts.append(f"Scénario solo : {s['solo']}")
    if s.get("initial"):
        facts.append("Disponible dès le début")
    if rev.get(idx):
        facts.append("Débloqué par : " + ", ".join(rev[idx]))
    if s.get("unlocks"):
        facts.append("Débloque : " + ", ".join(s["unlocks"]))
    if s.get("blocks"):
        facts.append("Bloque : " + ", ".join(s["blocks"]))
    if s.get("forcedLinks") or s.get("links"):
        facts.append("Enchaîne vers : " + ", ".join(s.get("forcedLinks", []) + s.get("links", [])))
    if s.get("requirements"):
        facts.append("Conditions : " + _requirements(s["requirements"]))
    if s.get("monsters"):
        facts.append("Monstres : " + _names(s["monsters"], labels))
    if s.get("allies"):
        facts.append("Alliés : " + _names(s["allies"], labels))
    if s.get("objectives"):
        facts.append("Objectifs : " + ", ".join(o.get("name", "?") for o in s["objectives"]))
    if s.get("rewards"):
        facts.append("Récompenses : " + _rewards(s["rewards"], labels))
    if s.get("lootDeckConfig"):
        facts.append("Paquet de butin : " + ", ".join(f"{k} {v}" for k, v in s["lootDeckConfig"].items()))
    if s.get("eventType"):
        facts.append(f"Événement de route : {s['eventType']}")
    if s.get("errata"):
        facts.append(f"Errata : {s['errata']}")
    lines += [f"- {f}" for f in facts]
    return "\n".join(lines) + "\n"


def _ref(s, labels):
    return resolve(lookup(labels, s[5:]) or s, labels) if s.startswith("data.") else s


def _cond(c, labels):
    if not c:
        return ""
    if isinstance(c, str):
        return _ref(c, labels)
    return f"si {c.get('type')} {', '.join(map(str, c.get('values', [])))}".strip()


def _effect(e, labels):
    if isinstance(e, str):
        return _ref(e, labels)
    vals = resolve(", ".join(_effect(v, labels) if isinstance(v, dict) else str(v) for v in e.get("values", [])), labels)
    cond = _cond(e.get("condition"), labels)
    if cond and not cond.startswith("si "):
        cond = "si " + cond
    prefix = f"({cond}) " if cond else ""
    return f"{prefix}{e['type']} {vals}".strip()


def event_md(ev, labels):
    def text(ref):
        return resolve(lookup(labels, ref[5:]) or "", labels) if ref else ""

    lines = [f"### {ev['cardId']} ({ev.get('type', '')})", "", text(ev.get("narrative")), ""]
    for opt in ev.get("options", []):
        label = opt.get("label") or "Résolution"
        lines.append(f"**{label}.** {text(opt.get('narrative'))}".rstrip())
        for out in opt.get("outcomes", []):
            head = _cond(out.get("condition"), labels)
            effects = "; ".join(_effect(e, labels) for e in out.get("effects", []))
            body = " — ".join(x for x in (text(out.get("narrative")), effects and f"[{effects}]") if x)
            if body:
                lines.append(f"- {head + ' : ' if head else ''}{body}")
        lines.append("")
    return "\n".join(lines)


def _sort_key(index):
    m = re.match(r"(\d+)(.*)", index)
    return (int(m.group(1)), m.group(2)) if m else (9999, index)


def main(src, out):
    labels = json.load(open(os.path.join(src, "label", "en.json"), encoding="utf-8"))
    labels.update(json.load(open(os.path.join(src, "label", "events", "en.json"), encoding="utf-8")))
    labels = labels.get("data", labels)

    scenarios = [json.load(open(f, encoding="utf-8")) for f in glob.glob(os.path.join(src, "scenarios", "*.json"))]
    scenarios.sort(key=lambda s: _sort_key(s["index"]))
    rev = unlocked_by(scenarios)
    with open(os.path.join(out, "scenarios.md"), "w", encoding="utf-8") as f:
        f.write("# Scénarios de Frosthaven\n\nGénéré depuis les données de Gloomhaven Secretariat "
                "(voir sources/donnees-ghs/VERSION.txt). Mise en place et déblocages seulement : "
                "le texte narratif et les règles spéciales sont dans le livre de scénarios.\n\n")
        for s in scenarios:
            f.write(scenario_md(s, labels, rev) + "\n")

    events = json.load(open(os.path.join(src, "events.json"), encoding="utf-8"))
    with open(os.path.join(out, "evenements.md"), "w", encoding="utf-8") as f:
        f.write("# Événements de Frosthaven\n\nTexte anglais des cartes, généré depuis les données de "
                "Gloomhaven Secretariat. Les effets entre crochets sont bruts.\n\n")
        for kind in sorted({e.get("type", "") for e in events}):
            f.write(f"## {kind}\n\n")
            for ev in events:
                if ev.get("type", "") == kind:
                    f.write(event_md(ev, labels) + "\n")
    print(f"{len(scenarios)} scénarios, {len(events)} événements")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
