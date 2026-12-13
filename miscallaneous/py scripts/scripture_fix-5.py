from pathlib import Path
import sys

OLD_TEXT = r"""    scriptures: [
      {
        reference: "Romans 12:11-12, 1Thessalonians 5:17,19,18",
        verse: "Not slothful in business;\nfervent in THE SPIRIT;\nserving THE LORD;\nrejoicing in hope;\npatient in tribulation;\n\ncontinuing steadfastly in prayer\npray without ceasing.\nquench not THE SPIRIT.\n\nin every thing \"give thanks\": for this is the will of GOD ALMIGHTY in Christ Jesus concerning you."
      },
      {
        reference: "Matthew 26:41",
        verse: "(KJV)\nwatch and \"pray\", that ye enter not into temptation: THE SPIRIT indeed is willing, but the flesh is weak.\n\n(MSB)\nstay alert; be in \"prayer\" so you don't wander into temptation without even knowing you're in danger. There is a part of you that is eager, ready for anything in GOD. But there's another part that's as lazy as an old dog sleeping by the fire (your flesh).\""
      }
    ],"""

NEW_TEXT = r"""    scriptures: [
      {
        reference: "Romans 12:11-12, 1Thessalonians 5:17,19,18",
        verse: "Not slothful in business;\nFervent in THE SPIRIT;\nServing THE LORD;\nRejoicing in hope;\nPatient in tribulation;\n\nContinuing steadfastly in prayer\nPray without ceasing.\nQuench not THE SPIRIT.\n\nIn every thing \"Give Thanks\": for this is the will of GOD ALMIGHTY in Christ Jesus concerning you."
      },
      {
        reference: "Matthew 26:41",
        verse: "(KJV)\nWatch and \"pray\", that ye enter not into temptation: THE SPIRIT indeed is willing, but the flesh is weak.\n\n(MSB)\nStay alert; be in \"prayer\" so you don't wander into temptation without even knowing you're in danger. There is a part of you that is eager, ready for anything in GOD. But there's another part that's as lazy as an old dog sleeping by the fire (your flesh).\""
      }
    ],"""


def scan_files(folder: Path):
    js_files = sorted(folder.rglob("*.js"))
    matches = []

    for file_path in js_files:
        try:
            content = file_path.read_text(encoding="utf-8")
        except Exception as exc:
            print(f"[Warning] Could not read {file_path}: {exc}")
            continue

        count = content.count(OLD_TEXT)
        if count > 0:
            matches.append((file_path, count))

    return len(js_files), matches


def apply_replacements(matches):
    updated_files = 0
    total_replaced = 0

    for file_path, count in matches:
        content = file_path.read_text(encoding="utf-8")
        updated_content = content.replace(OLD_TEXT, NEW_TEXT)
        file_path.write_text(updated_content, encoding="utf-8")
        updated_files += 1
        total_replaced += count
        print(f"  [Updated] {file_path} ({count} occurrence(s))")

    print(f"\nDone. Updated {updated_files} file(s), {total_replaced} replacement(s) made.")


def main():
    target_arg = sys.argv[1] if len(sys.argv) > 1 else "."
    folder = Path(target_arg).resolve()

    if not folder.exists() or not folder.is_dir():
        print(f"Error: '{folder}' is not a valid directory.")
        sys.exit(1)

    print(f"Scanning '{folder}' (including current folder and all subfolders) for .js files...\n")
    total_scanned, matches = scan_files(folder)

    print(f"Scan complete: {total_scanned} .js file(s) checked.")
    if not matches:
        print("No exact matches found. Nothing to replace.")
        return

    total_occurrences = sum(count for _, count in matches)
    print(f"\nFound {total_occurrences} exact match(es) across {len(matches)} file(s):")
    for file_path, count in matches:
        rel_path = file_path.relative_to(folder)
        print(f"  - {rel_path} ({count} match(es))")

    while True:
        answer = input("\nDo you want to continue and replace these matches? [y/n]: ").strip().lower()
        if answer in ("y", "yes"):
            print("\nReplacing matches...")
            apply_replacements(matches)
            break
        elif answer in ("n", "no"):
            print("\nCancelled. No files were modified.")
            break
        else:
            print("Please enter 'y' or 'n'.")


if __name__ == "__main__":
    main()