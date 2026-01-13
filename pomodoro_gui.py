import time
import tkinter as tk
from tkinter import messagebox

class PomodoroApp:
    def __init__(self, root):
        self.root = root
        root.title("Pomodoro")

        # Durum
        self.running = False
        self.mode = "work"  # work / break
        self.pomo_count = 0
        self.remaining = 0
        self.timer_id = None

        # UI
        tk.Label(root, text="Çalışma (dk)").grid(row=0, column=0, padx=8, pady=6, sticky="e")
        tk.Label(root, text="Mola (dk)").grid(row=1, column=0, padx=8, pady=6, sticky="e")

        self.work_var = tk.StringVar(value="25")
        self.break_var = tk.StringVar(value="5")

        tk.Entry(root, textvariable=self.work_var, width=8).grid(row=0, column=1, padx=8, pady=6)
        tk.Entry(root, textvariable=self.break_var, width=8).grid(row=1, column=1, padx=8, pady=6)

        self.title_label = tk.Label(root, text="Hazır", font=("Helvetica", 16))
        self.title_label.grid(row=2, column=0, columnspan=2, padx=8, pady=(10, 4))

        self.time_label = tk.Label(root, text="00:00", font=("Helvetica", 36))
        self.time_label.grid(row=3, column=0, columnspan=2, padx=8, pady=6)

        self.count_label = tk.Label(root, text="Tamamlanan Pomodoro: 0")
        self.count_label.grid(row=4, column=0, columnspan=2, padx=8, pady=(0, 10))

        btn_frame = tk.Frame(root)
        btn_frame.grid(row=5, column=0, columnspan=2, pady=8)

        self.start_btn = tk.Button(btn_frame, text="Başlat", width=10, command=self.start)
        self.start_btn.grid(row=0, column=0, padx=6)

        self.pause_btn = tk.Button(btn_frame, text="Duraklat", width=10, command=self.pause, state="disabled")
        self.pause_btn.grid(row=0, column=1, padx=6)

        self.reset_btn = tk.Button(btn_frame, text="Sıfırla", width=10, command=self.reset)
        self.reset_btn.grid(row=0, column=2, padx=6)

        self.update_time_label(0)

    def parse_minutes(self, s):
        s = s.strip()
        if not s.isdigit() or int(s) <= 0:
            raise ValueError
        return int(s)

    def update_time_label(self, seconds):
        mins = seconds // 60
        secs = seconds % 60
        self.time_label.config(text=f"{mins:02d}:{secs:02d}")

    def tick(self):
        if not self.running:
            return

        if self.remaining <= 0:
            # Tur bitti
            self.root.bell()

            if self.mode == "work":
                self.pomo_count += 1
                self.count_label.config(text=f"Tamamlanan Pomodoro: {self.pomo_count}")
                self.mode = "break"
                self.title_label.config(text="Mola")
                self.remaining = self.break_min * 60
                messagebox.showinfo("Pomodoro", "Çalışma bitti! Mola zamanı.")
            else:
                self.mode = "work"
                self.title_label.config(text="Çalışma")
                self.remaining = self.work_min * 60
                messagebox.showinfo("Pomodoro", "Mola bitti! Çalışma zamanı.")

            self.update_time_label(self.remaining)

        else:
            self.update_time_label(self.remaining)
            self.remaining -= 1

        self.timer_id = self.root.after(1000, self.tick)

    def start(self):
        if self.running:
            return
        try:
            self.work_min = self.parse_minutes(self.work_var.get())
            self.break_min = self.parse_minutes(self.break_var.get())
        except ValueError:
            messagebox.showerror("Hata", "Lütfen dakika alanlarına pozitif bir sayı yaz.")
            return

        # İlk başlatmada mod ayarla
        if self.remaining == 0:
            self.mode = "work"
            self.title_label.config(text="Çalışma")
            self.remaining = self.work_min * 60

        self.running = True
        self.start_btn.config(state="disabled")
        self.pause_btn.config(state="normal")
        self.tick()

    def pause(self):
        if not self.running:
            return
        self.running = False
        if self.timer_id is not None:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None
        self.start_btn.config(state="normal")
        self.pause_btn.config(state="disabled")
        self.title_label.config(text="Duraklatıldı")

    def reset(self):
        self.pause()
        self.mode = "work"
        self.remaining = 0
        self.pomo_count = 0
        self.count_label.config(text="Tamamlanan Pomodoro: 0")
        self.title_label.config(text="Hazır")
        self.update_time_label(0)

if __name__ == "__main__":
    root = tk.Tk()
    app = PomodoroApp(root)
    root.mainloop()
