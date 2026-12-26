This Python script asks for a lower and upper bound, chooses a random integer
within that inclusive range, and gives the player five attempts to guess it.

## Run

```bash
python3 guess-the-number.py
```

## Test

Run the test suite from the repository root:

```bash
python3 -m unittest discover -s python-test-files/guess-the-number -p 'test*.py' -v
```

The tests cover winning, guesses that are too low or too high, losing after five
attempts, and inclusive random bounds.
