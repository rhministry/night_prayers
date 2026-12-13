from pathlib import Path
import sys

OLD_TEXT = """"Only through daily and persistent PRAYERS can a believer grow HIGHER spiritually (Luke 18:1)

True spiritual maturity begins when you can sustain a consistent prayer life that is built from DISCIPLINE rather than fleeting motivation (Romans 12:11-12, 1Thess 5:17-19)

A Christian who WILL NOT pray CANNOT Reign; Because prayer is the vehicle through which we download the GLORY & WILL OF GOD ALMIGHTY from Heaven into our lives!

In fact, Jesus never made prayer an option. If you MUST Overcome in life's battle, YOU MUST PRAY! As Christ Himself overcame through prayers likewise must every soldier for Christ PRAY ALWAYS! (Hebrews 5:7-10; Luke 21:36, 18:1, 22:44-46; 1Thess 5:17-25, Philippians 4:6, 13, 19, Matthew 26:41)\""""

NEW_TEXT = """"Only through daily and persistent prayers can a believer grow higher spiritually (Luke 18:1)

True spiritual maturity begins when you can sustain a consistent prayer life that is built from discipline rather than fleeting motivation (Romans 12:11-12, 1Thess 5:17-19)

A Christian who will not Pray cannot Reign; Because prayer is the vehicle through which we download the Glory & will of GOD ALMIGHTY from Heaven into our lives!

In fact, Jesus never made prayer an option. If you MUST Overcome in life's battle, YOU MUST PRAY! As Christ Himself overcame through prayers likewise must every soldier for Christ PRAY ALWAYS! (Hebrews 5:7-10; Luke 21:36, 18:1, 22:44-46; 1Thess 5:17-25, Philippians 4:6, 13, 19, Matthew 26:41)\""""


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