# ATM Simulator (v1)

A simple command line ATM written in Python. I built it on my second day of learning Python to practise variables, input, conditions and loops.

## Features

- PIN check with 3 attempts
- Check balance
- Deposit money (amount must be more than 0)
- Withdraw money (multiples of 500, up to the current balance)
- Counts successful deposits and withdrawals
- Shows the final balance on exit

## How to run

1. Install Python 3.
2. Download `atm.py`.
3. Run:

```bash
python atm.py
```

The demo PIN is `1234` and the starting balance is `5000`.

## Known limitations

- Typing text instead of a number crashes the program
- Any menu option other than 1, 2 or 3 exits
- Withdrawing with a balance of 0 gets stuck in a loop
- No breakdown of notes on withdrawal
- A blocked card still shows the final balance

## Planned for v2

- Shorter, cleaner code
- Fix the limitations above
- Show notes given (5000, 1000, 500)