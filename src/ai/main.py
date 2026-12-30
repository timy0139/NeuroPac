# main.py (ia) : lance des parties jouées par une ia, SANS affichage.
# Exemple : python src/ai/main.py random --games 100
import argparse
import sys
import time
from pathlib import Path

# Les modules du jeu (utils, tilemap, environment...) sont dans src/game, pas dans
# src/ai : on ajoute ce dossier à la liste où Python cherche les imports.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "game"))

import utils
from simulator import Simulator
from ia_gloutonne import Ia_gloutonne
from random_ia import Random_ia
from rewards import reward_from_score
from runner import evaluate
from tilemap import TileMap

# Les IA disponibles : nom -> classe
AGENTS = {"random": Random_ia, "glouton": Ia_gloutonne}

def main():
    parser = argparse.ArgumentParser(description="Fait jouer une IA à NeuroPac sans affichage")
    parser.add_argument("agent", choices=AGENTS.keys(), help="quelle IA faire jouer")
    parser.add_argument("--games", type=int, default=100, help="nombre de parties")
    parser.add_argument("--seconds", type=int, default=60, help="durée d'une partie (secondes de jeu)")
    parser.add_argument("--watch", action="store_true", help="regarder UNE partie de l'IA à l'écran")
    parser.add_argument("--seed", type=int, default=0, help="graine aléatoire (résultats reproductibles)")
    args = parser.parse_args()

    if args.watch:
        from game import Game          # importé ici : ça charge pygame inutile sinon
        Game(ia=AGENTS[args.agent](seed=args.seed), max_seconds=args.seconds).run()
        return
    
    # load_graphics=False : on ne charge aucune image, aucune fenêtre ne s'ouvre
    env = Simulator(TileMap(utils.MAP_FILE, render=False), max_seconds=args.seconds)
    agent = AGENTS[args.agent](seed=args.seed)

    start = time.perf_counter()
    r = evaluate(env, agent, reward_from_score, args.games)
    elapsed = time.perf_counter() - start

    print(f"IA '{args.agent}' | {r['games']} parties de {args.seconds} s de jeu")
    print(f"score moyen {r['mean']:.1f} (écart-type {r['stdev']:.1f}) | meilleur {r['best']} | pire {r['worst']} | victoires {r['wins']}")
    print(f"calculé en {elapsed:.2f} s réelles")


if __name__ == "__main__":
    main()