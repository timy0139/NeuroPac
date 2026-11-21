import random
from simulator import ACTIONS


class Random_ia:
    def __init__(self, seed=None):
        # graine aléatoire pour évité les mêmes résultats
        self.rng = random.Random(seed)


    def action(self, observation):
        return self.rng.choice(ACTIONS)