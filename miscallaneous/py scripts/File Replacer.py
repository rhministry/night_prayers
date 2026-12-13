from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext


class JsFindReplaceApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("JS Multi-Folder Find & Replace")
        self.root.geometry("760x640")

        self.matched_files = []  # list of (Path, occurrence_count)

        # --- Folder selection ---
        folder_frame = tk.LabelFrame(root, text="Target Folder (includes subfolders & subdirectories)", padx=8, pady=6)
        folder_frame.pack(fill="x", padx=10, pady=(10, 5))

        self.folder_var = tk.StringVar(value=str(Path.cwd()))
        tk.Entry(folder_frame, textvariable=self.folder_var).pack(side="left", fill="x", expand=True, padx=(0, 6))
        tk.Button(folder_frame, text="Browse...", command=self.browse_folder).pack(side="left")

        # --- Find text ---
        find_frame = tk.LabelFrame(root, text="Find Text (exact match)", padx=8, pady=6)
        find_frame.pack(fill="both", expand=True, padx=10, pady=5)

        self.find_box = scrolledtext.ScrolledText(find_frame, height=6, wrap="word")
        self.find_box.pack(fill="both", expand=True)

        # --- Replace text ---
        replace_frame = tk.LabelFrame(root, text="Replace With", padx=8, pady=6)
        replace_frame.pack(fill="both", expand=True, padx=10, pady=5)

        self.replace_box = scrolledtext.ScrolledText(replace_frame, height=6, wrap="word")
        self.replace_box.pack(fill="both", expand=True)

        # --- Action buttons ---
        btn_frame = tk.Frame(root, padx=10, pady=6)
        btn_frame.pack(fill="x")

        self.scan_btn = tk.Button(btn_frame, text="1. Scan .js Files", command=self.scan_files, width=18)
        self.scan_btn.pack(side="left", padx=(0, 8))

        self.replace_btn = tk.Button(
            btn_frame,
            text="2. Replace Matches",
            command=self.replace_matches,
            width=18,
            state="disabled",
        )
        self.replace_btn.pack(side="left", padx=(0, 8))

        tk.Button(btn_frame, text="Clear Inputs", command=self.clear_inputs, width=14).pack(side="right")

        # --- Results log ---
        log_frame = tk.LabelFrame(root, text="Scan / Replacement Log", padx=8, pady=6)
        log_frame.pack(fill="both", expand=True, padx=10, pady=(5, 10))

        self.log_box = scrolledtext.ScrolledText(log_frame, height=8, wrap="word", state="disabled")
        self.log_box.pack(fill="both", expand=True)

    def log(self, message: str):
        self.log_box.config(state="normal")
        self.log_box.insert("end", message + "\n")
        self.log_box.see("end")
        self.log_box.config(state="disabled")

    def clear_log(self):
        self.log_box.config(state="normal")
        self.log_box.delete("1.0", "end")
        self.log_box.config(state="disabled")

    def browse_folder(self):
        selected = filedialog.askdirectory(initialdir=self.folder_var.get() or str(Path.cwd()))
        if selected:
            self.folder_var.set(selected)
            self.replace_btn.config(state="disabled")
            self.matched_files = []

    def clear_inputs(self):
        self.find_box.delete("1.0", "end")
        self.replace_box.delete("1.0", "end")
        self.replace_btn.config(state="disabled")
        self.matched_files = []

    def get_find_text(self) -> str:
        # tk Text widgets always append a trailing newline at "end-1c"
        return self.find_box.get("1.0", "end-1c")

    def get_replace_text(self) -> str:
        return self.replace_box.get("1.0", "end-1c")

    def scan_files(self):
        folder = Path(self.folder_var.get().strip())
        if not folder.exists() or not folder.is_dir():
            messagebox.showerror("Invalid Folder", "Please select a valid folder.")
            return

        find_text = self.get_find_text()
        if not find_text:
            messagebox.showwarning("Missing Find Text", "Please enter the text you want to search for.")
            return

        self.clear_log()
        self.matched_files = []
        self.replace_btn.config(state="disabled")

        js_files = sorted(folder.rglob("*.js"))
        total_occurrences = 0

        self.log(f"Scanning '{folder}' ({len(js_files)} .js file(s) found)...")

        for file_path in js_files:
            try:
                content = file_path.read_text(encoding="utf-8")
            except Exception as exc:
                self.log(f"[Warning] Could not read {file_path}: {exc}")
                continue

            count = content.count(find_text)
            if count > 0:
                self.matched_files.append((file_path, count))
                total_occurrences += count
                rel_path = file_path.relative_to(folder)
                self.log(f"  [Match] {rel_path} -> {count} occurrence(s)")

        self.log("-" * 50)
        if self.matched_files:
            self.log(
                f"Found {total_occurrences} occurrence(s) across {len(self.matched_files)} file(s). "
                "Click '2. Replace Matches' to apply."
            )
            self.replace_btn.config(state="normal")
        else:
            self.log("No matches found.")

    def replace_matches(self):
        if not self.matched_files:
            messagebox.showinfo("Nothing to Replace", "Run a scan with matches first.")
            return

        find_text = self.get_find_text()
        replace_text = self.get_replace_text()
        folder = Path(self.folder_var.get().strip())
        total_occurrences = sum(count for _, count in self.matched_files)

        confirm = messagebox.askyesno(
            "Confirm Replacement",
            f"Replace {total_occurrences} occurrence(s) across {len(self.matched_files)} file(s)?\n\n"
            "Make sure you have a backup of your files first.",
        )
        if not confirm:
            self.log("Replacement cancelled by user.")
            return

        updated_files = 0
        total_replaced = 0

        for file_path, _ in self.matched_files:
            try:
                content = file_path.read_text(encoding="utf-8")
                count_now = content.count(find_text)
                if count_now > 0:
                    updated_content = content.replace(find_text, replace_text)
                    file_path.write_text(updated_content, encoding="utf-8")
                    updated_files += 1
                    total_replaced += count_now
                    rel_path = file_path.relative_to(folder)
                    self.log(f"  [Replaced] {rel_path} ({count_now} occurrence(s))")
            except Exception as exc:
                self.log(f"[Error] Failed to update {file_path}: {exc}")

        self.log(f"Done. Updated {updated_files} file(s), {total_replaced} replacement(s) made.")
        self.replace_btn.config(state="disabled")
        self.matched_files = []


def main():
    root = tk.Tk()
    app = JsFindReplaceApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()