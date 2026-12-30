import sys
sys.path.insert(0, "src/game")
import utils
from tilemap import TileMap
from simulator import Simulator

env = Simulator(TileMap(utils.MAP_FILE, render=False), max_seconds=20)
obs = env.reset()
for i in range(100):
    obs, info, done = env.step("left")
    print(f"pas {i+1}: case {(obs['col'], obs['row'])} {info} t={obs['ms_passés']:.1f} ms")