#PomodoroAPP 4 learning py
import time
import tkinter as tk
from threading import Thread
from datetime import datetime
import csv 
print("Welcome to the Pomodoro Timer!")
class Pomodoro:
    def __init__(self, duration, short_break, long_break, sessions, update_ui, save_history=True):
        self.duration = duration
        self.short_break = short_break
        self.long_break = long_break
        self.sessions = sessions
        self.update_ui = update_ui

        self.duration_seconds = duration * 60
        self.short_break_seconds = short_break * 60
        self.long_break_seconds = long_break * 60
        self.save_csv = save_history
        self.history = []
    def save_history_to_csv(self, filename="pomodoro_history.csv"):
        with open(filename, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Session", "Type", "Start", "End", "Duration (min)"])
            for row in self.history:
                writer.writerow([
                    row["session"],
                    row["tipo"],
                    row["inicio"].strftime("%Y-%m-%d %H:%M:%S"),
                    row["fin"].strftime("%Y-%m-%d %H:%M:%S"),
                    row["duracion_min"]
                ])
    def countdown(self, total_seconds, label):
        segundos = total_seconds
        while segundos > 0:
            minutos = segundos // 60
            resto = segundos % 60
            self.update_ui(f"{label} — {minutos}:{resto:02d}")
            time.sleep(1)
            segundos -= 1

    def start(self):
        for session in range(1, self.sessions + 1):

            # ---- TRABAJO ----
            inicio = datetime.now()
            self.countdown(self.duration_seconds, "Work")
            fin = datetime.now()

            self.history.append({
                "session": session,
                "tipo": "trabajo",
                "inicio": inicio,
                "fin": fin,
                "duracion_min": self.duration
            })

            # ---- DESCANSO ----
            if session % 4 == 0:
                tipo = "descanso_largo"
                segundos = self.long_break_seconds
                duracion = self.long_break
            else:
                tipo = "descanso_corto"
                segundos = self.short_break_seconds
                duracion = self.short_break

            inicio = datetime.now()
            self.countdown(segundos, tipo.replace("_", " ").title())
            fin = datetime.now()

            self.history.append({
                "session": session,
                "tipo": tipo,
                "inicio": inicio,
                "fin": fin,
                "duracion_min": duracion
            })

        self.update_ui("All sessions completed 🎉")
        if self.save_csv:
            self.save_history_to_csv()
class PomodoroApp:
    def __init__(self, root):
        self.root = root
        root.title("Pomodoro App")

        tk.Label(root, text="Work (min):").grid(row=0, column=0)
        tk.Label(root, text="Short Break (min):").grid(row=1, column=0)
        tk.Label(root, text="Long Break (min):").grid(row=2, column=0)
        tk.Label(root, text="Sessions:").grid(row=3, column=0)

        self.work_entry = tk.Entry(root)
        self.short_entry = tk.Entry(root)
        self.long_entry = tk.Entry(root)
        self.sessions_entry = tk.Entry(root)

        self.work_entry.insert(0, "25")
        self.short_entry.insert(0, "5")
        self.long_entry.insert(0, "15")
        self.sessions_entry.insert(0, "4")

        self.work_entry.grid(row=0, column=1)
        self.short_entry.grid(row=1, column=1)
        self.long_entry.grid(row=2, column=1)
        self.sessions_entry.grid(row=3, column=1)

        self.status = tk.Label(root, text="Ready", font=("Arial", 12))
        self.status.grid(row=5, column=0, columnspan=2, pady=10)

        tk.Button(root, text="Start Pomodoro", command=self.start).grid(
            row=4, column=0, columnspan=2, pady=10
        )
        tk.Button(root,text="stop",command=lambda: print("Stop feature not implemented yet")).grid(
            row=9, column=0, columnspan=2, pady=10
        )
        tk.Button(root, text="Exit", command=root.quit).grid(
            row=7, column=0, columnspan=2, pady=10
        )
        tk.Button(root, text="Save History", command=self.save_history).grid(
            row=8, column=0, columnspan=2, pady=10
        )
    def save_history(self):
        if hasattr(self, "pomodoro"):
            self.pomodoro.save_history_to_csv()
            self.update_status("History saved 💾")
        else:
            self.update_status("No history to save")
            
    def update_status(self, text):
        self.status.config(text=text)

    def start(self):
        pomodoro = Pomodoro(
            duration=int(self.work_entry.get()),
            short_break=int(self.short_entry.get()),
            long_break=int(self.long_entry.get()),
            sessions=int(self.sessions_entry.get()),
            update_ui=self.update_status
        )

        Thread(target=pomodoro.start).start()
if __name__ == "__main__":
    root = tk.Tk()
    app = PomodoroApp(root)
    root.mainloop()
    