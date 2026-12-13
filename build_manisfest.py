from __future__ import annotations

import json
import re
from pathlib import Path

MONTH_NAMES = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
]
MONTH_TO_INDEX = {name: idx for idx, name in enumerate(MONTH_NAMES)}


def is_valid_calendar_date(year: int, month_index: int, day: int) -> bool:
    """Return True if (year, month_index, day) is a real calendar date."""
    if day < 1 or day > 31 or month_index < 0 or month_index > 11:
        return False
    days_in_month = [
        31,
        29 if (year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)) else 28,
        31, 30, 31, 30, 31, 31, 30, 31, 30, 31,
    ]
    return day <= days_in_month[month_index]


def build_manifest(base_dir: Path | None = None) -> Path:
    root = base_dir or Path(__file__).resolve().parent
    data_dir = root / "data"
    manifest_path = root / "manifest.js"

    # Key: (year, month_index, day) -> chosen Path
    chosen_by_date: dict[tuple[int, int, int], Path] = {}

    if data_dir.is_dir():
        for year_dir in sorted(data_dir.iterdir(), key=lambda p: p.name):
            if not year_dir.is_dir() or not re.fullmatch(r"\d{4}", year_dir.name):
                continue
            year = int(year_dir.name)

            for month_name in MONTH_NAMES:
                month_dir = year_dir / month_name
                if not month_dir.is_dir():
                    continue
                month_index = MONTH_TO_INDEX[month_name]

                # Sort candidate day files so "3.js" comes before "03.js" or other variants
                day_files = sorted(
                    [
                        p for p in month_dir.iterdir()
                        if p.is_file() and re.fullmatch(r"0?\d{1,2}\.js", p.name)
                    ],
                    key=lambda p: (len(p.stem), p.name),
                )

                for js_file in day_files:
                    day = int(js_file.stem)
                    if not is_valid_calendar_date(year, month_index, day):
                        continue

                    key = (year, month_index, day)
                    if key not in chosen_by_date:
                        chosen_by_date[key] = js_file

    sorted_dates = sorted(chosen_by_date.keys())
    iso_dates = [
        f"{year:04d}-{month_index + 1:02d}-{day:02d}"
        for year, month_index, day in sorted_dates
    ]

    formatted_items = ",\n".join(f"  {json.dumps(d)}" for d in iso_dates)
    content = (
        "window.PRAYER_MANIFEST = [\n"
        f"{formatted_items}\n"
        "];\n"
    )

    manifest_path.write_text(content, encoding="utf-8")
    return manifest_path


if __name__ == "__main__":
    output_file = build_manifest()
    print(f"Wrote {output_file}")