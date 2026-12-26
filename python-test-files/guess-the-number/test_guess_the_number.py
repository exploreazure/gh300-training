import importlib.util
import io
import unittest
from pathlib import Path
from unittest.mock import patch


SCRIPT = Path(__file__).with_name("guess-the-number.py")
SPEC = importlib.util.spec_from_file_location("guess_the_number", SCRIPT)
game = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(game)


class GuessTheNumberTests(unittest.TestCase):
    def run_game(self, answers, secret):
        output = io.StringIO()

        def fake_input(prompt):
            return str(answers.pop(0))

        def fake_print(*args):
            output.write(" ".join(str(arg) for arg in args))
            output.write("\n")

        result = game.play_game(
            input_fn=fake_input,
            print_fn=fake_print,
            randint_fn=lambda lower, upper: secret,
        )
        return result, output.getvalue()

    def test_winning_guess_reports_attempt_number(self):
        won, output = self.run_game([1, 10, 7], 7)

        self.assertTrue(won)
        self.assertIn("Congratulations you did it in  1  try", output)
        self.assertIn("Thank you for playing", output)

    def test_guess_too_small_shows_hint(self):
        won, output = self.run_game([1, 10, 4, 7], 7)

        self.assertTrue(won)
        self.assertIn("You guessed too small!", output)

    def test_guess_too_high_shows_hint(self):
        won, output = self.run_game([1, 10, 9, 7], 7)

        self.assertTrue(won)
        self.assertIn("You Guessed too high!", output)

    def test_five_wrong_guesses_loses_and_reveals_number(self):
        won, output = self.run_game([1, 10, 2, 3, 4, 5, 6], 7)

        self.assertFalse(won)
        self.assertIn("The number is 7", output)
        self.assertIn("Better Luck Next time!", output)

    def test_random_secret_is_inclusive_of_bounds(self):
        with patch.object(game.random, "randint", wraps=game.random.randint) as randint:
            game.play_game(
                input_fn=lambda prompt: "1" if "Lower" in prompt else ("10" if "upper" in prompt.lower() else "1"),
                print_fn=lambda *args: None,
                randint_fn=randint,
            )

        randint.assert_called_once_with(1, 10)


if __name__ == "__main__":
    unittest.main()
