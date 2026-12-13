from pathlib import Path


def collect_unique_chars(
    root_dir: Path, pattern: str = "*.js"
) -> tuple[list[str], list[Path]]:
  unique_chars: set[str] = set()
  matched_files: list[Path] = []

  for js_file in root_dir.rglob(pattern):
    if not js_file.is_file():
      continue
    matched_files.append(js_file)

    content = js_file.read_text(encoding="utf-8", errors="replace")
    unique_chars.update(content)

  sorted_chars = sorted(unique_chars, key=ord)
  return sorted_chars, matched_files


def format_char_line(ch: str) -> str:
  code_point = f"U+{ord(ch):04X}"
  if ch == "\n":
    display = r"\n (Newline)"
  elif ch == "\r":
    display = r"\r (Carriage Return)"
  elif ch == "\t":
    display = r"\t (Tab)"
  elif ch == " ":
    display = "' ' (Space)"
  else:
    display = ch
  return f"{code_point:<8} | {display}"


if __name__ == "__main__":
  # Scans the directory where this script is located (and all subfolders)
  base_dir = Path(__file__).resolve().parent
  output_file = base_dir / "character_census.txt"

  chars, files = collect_unique_chars(base_dir)

  lines = [
      f"Scanned {len(files)} .js file(s) in: {base_dir}",
      f"Total unique characters: {len(chars)}",
      "-" * 40,
      *(format_char_line(ch) for ch in chars),
  ]
  report = "\n".join(lines)

  # Save to character_census.txt in the same folder
  output_file.write_text(report + "\n", encoding="utf-8")

  # Also print to console
  print(report)
  print(f"\nSaved census report to: {output_file}")