from collections import Counter
from pathlib import Path
import re
import unicodedata

# --- CONFIGURATION ---
# True  = Scan ONLY string literals inside the JS files (the prayer/scripture text).
# False = Scan the entire JS file (strings + JS variable/property names, excluding comments).
STRINGS_ONLY = True

# True  = Treat "Jesus" and "JESUS" as the same word (stores lowercase, plus shows original forms).
# False = Keep exact casing separate ("Amen" vs "AMEN").
CASE_INSENSITIVE = False

# --- REGEX PATTERNS ---
# Matches JS strings ('...', "...", `...`) or comments (//..., /*...*/) safely
JS_TOKEN_PATTERN = re.compile(
    r"""
    (?P<block_comment>/\*[\s\S]*?\*/)
  | (?P<line_comment>//[^\r\n]*)
  | (?P<double_quote>"(?:\\.|[^"\\\r\n])*")
  | (?P<single_quote>'(?:\\.|[^'\\\r\n])*')
  | (?P<template_literal>`(?:\\.|[^`\\])*`)
    """,
    re.VERBOSE,
)

# Matches words composed of letters, allowing internal apostrophes (' or ’) and hyphens (-)
# Examples matched: "FATHER", "Jesus'", "MASTER'S", "stiff-necked", "re-enlist", "isn't"
WORD_PATTERN = re.compile(
    r"""
    [^\W\d_]+                          # Leading letter(s) (Unicode-aware, excludes digits & _)
    (?:['’\-][^\W\d_]+)*               # Optional internal hyphen/apostrophe + more letters
    ['’]?                              # Optional trailing possessive apostrophe (e.g., Jesus')
    """,
    re.VERBOSE | re.UNICODE,
)


def decode_js_string_literal(raw_literal: str) -> str:
  """Strips outer quotes and decodes common JS escape sequences."""
  inner = raw_literal[1:-1]
  # Decode common escapes so '\nWord' becomes '\nWord' (actual newline) instead of 'nWord'
  replacements = {
      r"\\n": "\n",
      r"\\r": "\r",
      r"\\t": "\t",
      r"\\\"": '"',
      r"\\'": "'",
      r"\\`": "`",
      r"\\\\": "\\",
  }
  for esc, actual in replacements.items():
    inner = inner.replace(esc, actual)
  return inner


def extract_scannable_text(js_content: str, strings_only: bool) -> str:
  """Extracts clean text from JS source while stripping comments and handling string escapes."""
  chunks: list[str] = []
  last_idx = 0

  for match in JS_TOKEN_PATTERN.finditer(js_content):
    # Text outside strings/comments (JS code keywords, identifiers, numbers, punctuation)
    if not strings_only and match.start() > last_idx:
      chunks.append(js_content[last_idx : match.start()])

    if match.lastgroup in ("double_quote", "single_quote", "template_literal"):
      chunks.append(decode_js_string_literal(match.group(0)))

    last_idx = match.end()

  if not strings_only and last_idx < len(js_content):
    chunks.append(js_content[last_idx:])

  return "\n".join(chunks)


def run_word_census(
    root_dir: Path, pattern: str = "*.js"
) -> tuple[Counter[str], dict[str, set[str]], list[Path]]:
  word_counts: Counter[str] = Counter()
  case_variants: dict[str, set[str]] = {}
  matched_files: list[Path] = []

  for js_file in sorted(root_dir.rglob(pattern)):
    if not js_file.is_file():
      continue
    matched_files.append(js_file)

    raw_js = js_file.read_text(encoding="utf-8", errors="replace")
    clean_text = extract_scannable_text(raw_js, strings_only=STRINGS_ONLY)
    clean_text = unicodedata.normalize("NFC", clean_text)

    for match in WORD_PATTERN.finditer(clean_text):
      word = match.group(0)
      key = word.lower() if CASE_INSENSITIVE else word
      word_counts[key] += 1
      case_variants.setdefault(key, set()).add(word)

  return word_counts, case_variants, matched_files


if __name__ == "__main__":
  base_dir = Path(__file__).resolve().parent
  output_file = base_dir / "word_census.txt"

  counts, variants, files = run_word_census(base_dir)
  sorted_words = sorted(counts.keys(), key=lambda w: (w.lower(), w))

  non_ascii_words = [w for w in sorted_words if not w.isascii()]

  lines = [
      f"Scanned {len(files)} .js file(s) in: {base_dir}",
      f"Mode: {'STRINGS_ONLY' if STRINGS_ONLY else 'FULL_JS_SOURCE'} | "
      f"{'CASE_INSENSITIVE' if CASE_INSENSITIVE else 'CASE_SENSITIVE'}",
      f"Total unique words: {len(sorted_words)}",
      f"Total word occurrences: {sum(counts.values())}",
      f"Words containing non-ASCII characters: {len(non_ascii_words)}",
      "-" * 65,
  ]

  if non_ascii_words:
    lines.append(
        "NON-ASCII WORDS DETECTED (e.g. curly apostrophes or foreign letters):"
    )
    for w in non_ascii_words:
      lines.append(f"  {w} (count: {counts[w]})")
    lines.append("-" * 65)

  lines.append(f"{'WORD':<35} | {'COUNT':>7}")
  lines.append("-" * 65)

  for word in sorted_words:
    if CASE_INSENSITIVE and len(variants[word]) > 1:
      forms = ", ".join(sorted(variants[word]))
      lines.append(f"{word:<35} | {counts[word]:>7}   [forms: {forms}]")
    else:
      lines.append(f"{word:<35} | {counts[word]:>7}")

  report = "\n".join(lines)
  output_file.write_text(report + "\n", encoding="utf-8")

  print(f"Scanned {len(files)} .js file(s).")
  print(f"Unique words: {len(sorted_words)} | Total occurrences: {sum(counts.values())}")
  print(f"Saved detailed report to: {output_file}")