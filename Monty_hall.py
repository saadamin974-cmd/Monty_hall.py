# monty_hall.py
# Proves switching wins 66.6% – 100k trials, <1s runtime

import random

def monty_hall(switch=True, trials=100_000):
    wins = 0
    for _ in range(trials):
        car = random.randint(0, 2)
        pick = random.randint(0, 2)
        goat = random.choice([i for i in range(3) if i != car and i != pick])
        if switch:
            pick = [i for i in range(3) if i != pick and i != goat][0]
        wins += (pick == car)
    return wins / trials

print(f"Switch = {monty_hall(True):.4f} win rate")
print(f"Stay  = {monty_hall(False):.4f} win rate")
