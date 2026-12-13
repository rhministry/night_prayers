from pathlib import Path
import sys

OLD_BLOCK = """    {
      text: "Father, for every area of my life that I'm yet stubborn, hardened, or stiff-necked, refusing to give up my sins and do YOUR perfect will, please chatise me and humble me from tonight. Lord, circumcise my heart and excise out of me every leaven of pride, rebellion, stubbornness, disobedience, ignorance and arrogance tonight in Jesus' Name. Amen. Hebrews 12:5-11 and you have forgotten the exhortation which speaks to you as to sons: \\"my son, do not despise the chastening of THE LORD, nor be discouraged when you are rebuked by HIM; for whom THE LORD loves HE chastens, and scourges every son whom HE receives.\\" 📌if you endure chastening, GOD deals with you as with sons; for what son is there whom a father does not chasten? But if you are without chastening, of which all have become partakers, then you are illegitimate and not sons. Furthermore, we have had human fathers who corrected us, and we paid them respect. 👉shall we not much more readily be in subjection to THE FATHER OF SPIRITS and live? For they indeed for a few days chastened us as seemed best to them, but HE for our profit, that we may be partakers of HIS HOLINESS.👈 now no chastening seems to be joyful for the present, but painful; nevertheless, afterward it yields the peaceable fruit of righteousness to those who have been trained by it.",
      scriptures: [
      ]
    },"""

NEW_BLOCK = """    {
      text: "Father, for every area of my life that I'm yet stubborn, hardened, or stiff-necked, refusing to give up my sins and do YOUR perfect will, please chatise me and humble me from tonight. Lord, circumcise my heart and excise out of me every leaven of pride, rebellion, stubbornness, disobedience, ignorance and arrogance tonight in Jesus' Name. Amen.",
      scriptures: [
        {
        reference: "Hebrews 12:5-11",
        verse: "And you have forgotten the exhortation which speaks to you as to sons: my son, do not despise the chastening of THE LORD, nor be discouraged when you are rebuked by HIM; for whom THE LORD loves HE chastens, and scourges every son whom HE receives. 📌if you endure chastening, GOD deals with you as with sons; for what son is there whom a father does not chasten? But if you are without chastening, of which all have become partakers, then you are illegitimate and not sons. Furthermore, we have had human fathers who corrected us, and we paid them respect. 👉shall we not much more readily be in subjection to THE FATHER OF SPIRITS and live? For they indeed for a few days chastened us as seemed best to them, but HE for our profit, that we may be partakers of HIS HOLINESS.👈 now no chastening seems to be joyful for the present, but painful; nevertheless, afterward it yields the peaceable fruit of righteousness to those who have been trained by it.",
        }
      ]
    },"""


def scan_files(folder: Path):
    # rglob("*.js") includes files in `folder` itself as well as all subdirectories
    js_files = sorted(folder.rglob("*.js"))
    matches = []  # list of (file_path, count)

    for file_path in js_files:
        try:
            content = file_path.read_text(encoding="utf-8")
        except Exception as exc:
            print(f"[Warning] Could not read {file_path}: {exc}")
            continue

        count = content.count(OLD_BLOCK)
        if count > 0:
            matches.append((file_path, count))

    return len(js_files), matches


def apply_replacements(matches):
    updated_files = 0
    total_replaced = 0

    for file_path, count in matches:
        content = file_path.read_text(encoding="utf-8")
        updated_content = content.replace(OLD_BLOCK, NEW_BLOCK)
        file_path.write_text(updated_content, encoding="utf-8")
        updated_files += 1
        total_replaced += count
        print(f"  [Updated] {file_path} ({count} occurrence(s))")

    print(f"\nDone. Updated {updated_files} file(s), {total_replaced} replacement(s) made.")


def main():
    # Defaults to current directory (".") if no folder path is given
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