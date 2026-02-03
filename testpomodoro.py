import unittest
from pomodoro import Pomodoro   # nombre del archivo principal
from datetime import datetime

class TestPomodoroHistory(unittest.TestCase):

    def test_history_is_filled(self):
        pomodoro = Pomodoro(
            duration=0,
            short_break=0,
            long_break=0,
            sessions=2,
            update_ui=lambda x: None
        )

        pomodoro.start()

        # 2 sesiones → 2 trabajos + 2 descansos = 4 registros
        self.assertEqual(len(pomodoro.history), 4)

    def test_history_structure(self):
        pomodoro = Pomodoro(
            duration=0,
            short_break=0,
            long_break=0,
            sessions=1,
            update_ui=lambda x: None
        )

        pomodoro.start()
        registro = pomodoro.history[0]

        self.assertIn("session", registro)
        self.assertIn("tipo", registro)
        self.assertIn("inicio", registro)
        self.assertIn("fin", registro)
        self.assertIn("duracion_min", registro)

    def test_dates_are_datetime(self):
        pomodoro = Pomodoro(
            duration=0,
            short_break=0,
            long_break=0,
            sessions=1,
            update_ui=lambda x: None,
            save_history=False
        )

        pomodoro.start()
        registro = pomodoro.history[0]

        self.assertIsInstance(registro["inicio"], datetime)
        self.assertIsInstance(registro["fin"], datetime)

if __name__ == "__main__":
    unittest.main()
