# fait jouer l'ia et donne ces résultats
import statistics

def play_episode(simulator, ia, reward_fonction):
    vue = simulator.reset()
    total_reward = 0.0
    steps = 0
    done = False
    while not done:
        action = ia.action(vue)
        vue, info, done = simulator.step(action)
        total_reward += reward_fonction(info)
        steps += 1
    return {"score": simulator.pacman.score, "reward": total_reward, "steps": steps,
            "seconds": simulator.ms_passés / 1000, "won": simulator.won}


def evaluate(env, ia, reward_fonction, games):
    results = [play_episode(env, ia, reward_fonction) for i in range(games)]
    scores = [result["score"] for result in results]
    return {"games": games, "mean": statistics.mean(scores),
            "stdev": statistics.pstdev(scores), "best": max(scores),
            "worst": min(scores), "wins": sum(1 for result in results if result["won"])}