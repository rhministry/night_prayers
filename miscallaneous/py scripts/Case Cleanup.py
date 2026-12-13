from pathlib import Path
import json
import re

# ==============================================================================
# CONFIGURATION
# ==============================================================================
DATA_DIR = Path(
    r"C:\Users\ebene\Documents\Ebenezer\Revival Group\The Walk on the Altar\Website\data"
)
PROPER_NOUNS_FILE = DATA_DIR / "proper_nouns.js"
PREVIEW_FILE = Path("casing_preview_9.txt")

# Keep True while inspecting previews; set False once verified
DRY_RUN = False

# String fields inside your prayer .js files to inspect/update
TARGET_KEYS = {"text", "verse", "note", "reference"}

# Exact phrases preserved verbatim regardless of casing rules
EXACT_PRESERVED_PHRASES = [
    "Jesus' Name",
    "Jesus’ Name",
    "❗VERY IMPORTANT ❗",
]

# Godhead & divine titles to keep in uppercase (standalone LORD/FATHER/SPIRIT removed)
GODHEAD_PHRASES = [
    "JEHOVAH RAPHA",
    "THE FATHER OF SPIRITS",
    "THE HOLY SPIRIT",
    "THE HOLY GHOST",
    "HEAVENLY FATHER",
    "HOLY FATHER",
    "GOD ALMIGHTY",
    "FATHER LORD",
    "THE FATHER",
    "THE SPIRIT",
    "HOLY SPIRIT",
    "HOLY GHOST",
    "FATHER GOD",
    "THE LORD",
    "MY LORD",
    "OUR LORD",
    "HIS LORD",
    "GOD",
    "GHOST",
    "SAVIOUR",
    "REDEEMER",
    "HOLINESS",
]

# Extra proper nouns / Bible books (including spaceless book prefixes)
EXTRA_PROPER_NOUNS = [
    "1 Chronicles",
    "2 Chronicles",
    "1 Corinthians",
    "2 Corinthians",
    "1 John",
    "2 John",
    "3 John",
    "1 Kings",
    "2 Kings",
    "1 Peter",
    "2 Peter",
    "1 Samuel",
    "2 Samuel",
    "1 Thessalonians",
    "2 Thessalonians",
    "1 Timothy",
    "2 Timothy",
    "1Chronicles",
    "2Chronicles",
    "1Corinthians",
    "2Corinthians",
    "1John",
    "2John",
    "3John",
    "1Kings",
    "2Kings",
    "1Peter",
    "2Peter",
    "1Samuel",
    "2Samuel",
    "1Thessalonians",
    "2Thessalonians",
    "1Timothy",
    "2Timothy",
    "1Thess",
    "2Thess",
    "1Cor",
    "2Cor",
    "1Pet",
    "2Pet",
    "1Tim",
    "2Tim",
    "1Sam",
    "2Sam",
    "1Kgs",
    "2Kgs",
    "1Chr",
    "2Chr",
    "Jehovah Jireh",
    "Jehovah Nissi",
    "Jehovah Shalom",
    "Jehovah",
]

# Pronouns: if already ALL CAPS -> keep ALL CAPS; if Initial Caps -> keep Initial Caps
PRONOUNS = {
    "you",
    "your",
    "yours",
    "yourself",
    "yourselves",
    "he",
    "him",
    "his",
    "himself",
    "she",
    "her",
    "hers",
    "herself",
    "it",
    "its",
    "itself",
    "we",
    "us",
    "our",
    "ours",
    "ourselves",
    "they",
    "them",
    "their",
    "theirs",
    "themselves",
    "me",
    "my",
    "mine",
    "myself",
    "thou",
    "thee",
    "thy",
    "thine",
    "thyself",
    "ye",
    "who",
    "whom",
    "whose",
}


def load_proper_nouns(js_path: Path) -> list[str]:
    godhead_lower = {p.lower() for p in GODHEAD_PHRASES}
    entries: list[str] = [
        n for n in EXTRA_PROPER_NOUNS if n.lower() not in godhead_lower
    ]

    if js_path.exists():
        content = js_path.read_text(encoding="utf-8")
        match = re.search(r"window\.PROPER_NOUNS\s*=\s*(\[[\s\S]*?\])\s*;", content)
        if match:
            raw_array = match.group(1)
            no_line_comments = re.sub(r"(?m)//.*$", "", raw_array)
            cleaned_json = re.sub(r",\s*\]", "]", no_line_comments)
            loaded = json.loads(cleaned_json)
            for item in loaded:
                if isinstance(item, str) and item.strip():
                    cleaned = item.strip()
                    # Exclude bare "May" so modal verb "may" in verses isn't capitalized
                    if cleaned.lower() == "may":
                        continue
                    # Skip entries covered by GODHEAD_PHRASES so they don't override uppercase
                    if cleaned.lower() in godhead_lower:
                        continue
                    entries.append(cleaned)

    seen = set()
    unique = []
    for term in entries:
        key = term.lower()
        if key not in seen:
            seen.add(key)
            unique.append(term)
    unique.sort(key=len, reverse=True)
    return unique


def protect_spans(text: str, placeholders: dict[str, str]) -> str:
    """Protect structural/braced spans first, then exact phrases, month May, vocative O, and cased pronouns."""

    def stash(token: str) -> str:
        key = f"@@TOKEN{len(placeholders)}@@"
        placeholders[key] = token
        return key

    # 1. Preserve literal \n escape sequences first
    text = re.sub(r"\\n", lambda m: stash(m.group(0)), text)

    # 2. Preserve { ... } blocks verbatim before inner phrase matching
    text = re.sub(r"\{[^{}]*\}", lambda m: stash(m.group(0)), text)

    # 3. Preserve exact phrases verbatim (case-insensitive match so casing never shifts)
    for phrase in sorted(EXACT_PRESERVED_PHRASES, key=len, reverse=True):
        if re.search(r"^\w|\w$", phrase):
            pattern = re.compile(rf"(?<!\w){re.escape(phrase)}(?!\w)", flags=re.IGNORECASE)
        else:
            pattern = re.compile(re.escape(phrase), flags=re.IGNORECASE)
        text = pattern.sub(lambda m, target=phrase: stash(target), text)

    # 4. Preserve month "May" when clearly used as a calendar month
    text = re.sub(
        r"\b(?:month of May|May\s+\d{1,4})\b",
        lambda m: stash(m.group(0)),
        text,
    )

    # 5. Preserve standalone vocative uppercase "O" (e.g. "O LORD", "O my GOD")
    text = re.sub(r"\bO\b", lambda m: stash(m.group(0)), text)

    # 6. Preserve pronouns that are ALREADY ALL-CAPS or Initial-Caps
    pronoun_alternation = "|".join(
        re.escape(w) for w in sorted(PRONOUNS, key=len, reverse=True)
    )
    pronoun_regex = re.compile(rf"\b({pronoun_alternation})\b", flags=re.IGNORECASE)

    def pronoun_stasher(match: re.Match) -> str:
        word = match.group(1)
        if word.isupper() or (word[0].isupper() and word[1:].islower()):
            return stash(word)
        return word

    text = pronoun_regex.sub(pronoun_stasher, text)

    return text


def restore_proper_and_godhead(text: str, proper_nouns: list[str]) -> str:
    """Restore canonical casing for proper nouns first, then Godhead phrases last."""
    for noun in proper_nouns:
        pattern = re.compile(r"\b" + re.escape(noun) + r"\b", flags=re.IGNORECASE)
        text = pattern.sub(noun, text)

    for phrase in sorted(GODHEAD_PHRASES, key=len, reverse=True):
        pattern = re.compile(r"\b" + re.escape(phrase) + r"\b", flags=re.IGNORECASE)
        text = pattern.sub(phrase, text)

    return text


def sentence_case_text(original: str, proper_nouns: list[str]) -> str:
    placeholders: dict[str, str] = {}
    working = protect_spans(original, placeholders)

    # Lowercase everything first so stray ALL CAPS words become normal casing
    working = working.lower()

    # Capitalize start of string or after sentence-ending punctuation (. ! ? … or real newline)
    working = re.sub(
        r"(^|[.!?…]+[\s\"'”’»\)\]]*|[\r\n]+)([a-z])",
        lambda m: m.group(1) + m.group(2).upper(),
        working,
    )

    # Capitalize standalone English "i"
    working = re.sub(r"\bi\b", "I", working)

    # Restore proper nouns and Godhead titles
    working = restore_proper_and_godhead(working, proper_nouns)

    # Restore protected tokens iteratively in case a restored span contains another token
    for _ in range(len(placeholders) + 1):
        prev = working
        for key, val in placeholders.items():
            working = working.replace(key.lower(), val).replace(key, val)
        if working == prev:
            break

    return working


def process_js_file(js_path: Path, proper_nouns: list[str]) -> list[tuple[str, str, str]]:
    content = js_path.read_text(encoding="utf-8")
    changes: list[tuple[str, str, str]] = []

    key_group = "|".join(re.escape(k) for k in sorted(TARGET_KEYS))
    pattern = re.compile(
        rf"""(?P<prefix>\b(?:{key_group})\s*:\s*)(?P<quote>["'])(?P<body>(?:\\.|(?!\2).)*)(?P=quote)""",
        flags=re.DOTALL,
    )

    def replacer(match: re.Match) -> str:
        prefix = match.group("prefix")
        quote = match.group("quote")
        body = match.group("body")

        updated_body = sentence_case_text(body, proper_nouns)
        if updated_body != body:
            field_name = re.match(r"\b([a-zA-Z0-9_]+)", prefix).group(1)
            changes.append((field_name, body, updated_body))
            return f"{prefix}{quote}{updated_body}{quote}"

        return match.group(0)

    new_content = pattern.sub(replacer, content)

    if not DRY_RUN and changes:
        js_path.write_text(new_content, encoding="utf-8")

    return changes


def main() -> None:
    proper_nouns = load_proper_nouns(PROPER_NOUNS_FILE)
    js_files = sorted(
        p for p in DATA_DIR.rglob("*.js") if p.resolve() != PROPER_NOUNS_FILE.resolve()
    )

    total_changes = 0
    preview_lines = [
        f"Mode: {'DRY_RUN (no files modified)' if DRY_RUN else 'APPLY (files updated)'}",
        f"Scanned {len(js_files)} .js file(s) in: {DATA_DIR}",
        f"Loaded {len(proper_nouns)} proper noun(s) (including built-in book prefixes)",
    ]

    for js_file in js_files:
        file_changes = process_js_file(js_file, proper_nouns)
        if file_changes:
            total_changes += len(file_changes)
            rel_path = js_file.relative_to(DATA_DIR)
            for field_name, before, after in file_changes:
                preview_lines.append("=" * 70)
                preview_lines.append(f"[{rel_path}] ({field_name})")
                preview_lines.append(f"  BEFORE: {before}")
                preview_lines.append(f"  AFTER : {after}")

    preview_lines.insert(3, f"Total modified string fields: {total_changes}")
    PREVIEW_FILE.write_text("\n".join(preview_lines) + "\n", encoding="utf-8")

    print(f"Done. Scanned {len(js_files)} files, {total_changes} field(s) changed.")
    print(f"Preview written to: {PREVIEW_FILE.resolve()}")


if __name__ == "__main__":
    main()