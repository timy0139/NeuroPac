import sprites
from entities import Entities
from pacman import Pacman

ACTIONS = ["left", "right", "up", "down"]

class Simulator:
    def __init__(self, tilemap, max_seconds=None):
        self.tilemap = tilemap
        self.ia = None
        self.max_miliseconds = None if max_seconds is None else max_seconds * 1000
        self.ms_passés = 0.0
        self.finished = False
        self.won = False
        self.pacman = None
        self.entities = []
        self.reset()

    def create_entities(self):
        entities = []
        for objet in self.tilemap.entities:
            name = objet["name"]
            if name == "pacman":
                self.pacman = Pacman(objet["x"], objet["y"], self.tilemap)
                entities.append(self.pacman)
                continue
            elif name in sprites.GHOST_ROWS:
                frames = sprites.ghost_frames(name)
            else:
                continue
            entities.append(Entities(name, objet["x"], objet["y"], frames, self.tilemap))
        return entities

    def reset(self):
        self.tilemap.reset()
        self.entities = self.create_entities()
        self.ms_passés = 0.0
        self.finished = False
        self.won = False
        if self.ia is not None:
            self.ia()
        return self.get_vue()

    def check_finished(self):
        if self.tilemap.gommes_left == 0:
            self.won = True
            self.finished = True
        elif self.max_miliseconds is not None and self.ms_passés >= self.max_miliseconds:
            self.finished = True

    def get_vue(self):
        return {
            "col": self.pacman.col,                 
            "row": self.pacman.row,
            "direction": self.pacman.direction,     
            "matrix": self.tilemap.matrix,          
            "score": self.pacman.score,
            "ms_passés": self.ms_passés,
            "max_miliseconds": self.max_miliseconds,
        }

    def step(self, action):
        if self.finished:
            return self.get_vue(), {"score_delta": 0, "moved": False}, True
            
        score_before = self.pacman.score
        position_before = (self.pacman.col, self.pacman.row)

        self.pacman.set_direction(action)
        self.ms_passés += self.pacman.step_tile()  
        self.check_finished()

        info = {
            "score_delta": self.pacman.score - score_before,
            "moved": (self.pacman.col, self.pacman.row) != position_before,
        }
        return self.get_vue(), info, self.finished

    def set_ia(self, ia):
        self.ia = ia
        self.arm_ia()

    def arm_ia(self):
        self.pacman.on_center = self.ask_ia    # à chaque centre de case
        self.ask_ia()                          # et une première fois au départ

    def ask_ia(self):
        self.pacman.set_direction(self.ia.action(self.get_vue()))

    def update(self, dt):
        if self.finished:
            return
        for entity in self.entities:
            entity.update(dt)
        self.ms_passés += dt
        self.check_finished()