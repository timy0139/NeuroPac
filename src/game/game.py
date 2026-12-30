import pygame
import debug
import utils
import sprites
from entities import Entities
from pacman import Pacman
from screen import Screen
from tilemap import TileMap
from hud import Hud
from simulator import Simulator

KEY_DIRECTIONS = {
    pygame.K_LEFT: "left", pygame.K_q: "left",
    pygame.K_RIGHT: "right", pygame.K_d: "right",
    pygame.K_UP: "up", pygame.K_z: "up",
    pygame.K_DOWN: "down", pygame.K_s: "down",
}
class Game:
    def __init__(self, ia=None, max_seconds=None):
        pygame.init()
        self.screen = Screen()
        self.hud = Hud()
        self.running = False
        self.debug = False
        self.ia = ia
        self.max_seconds = max_seconds
        self.tilemap = TileMap(utils.MAP_FILE)
        self.simulator = Simulator(self.tilemap, self.max_seconds)
        if self.ia is not None:
            self.simulator.set_ia(self.ia)

    def read_keyboard(self):
        keys = pygame.key.get_pressed()
        for key, direction in KEY_DIRECTIONS.items():
            if keys[key]:
                self.simulator.pacman.set_direction(direction)   
                break

    def create_entities(self):
        self.tilemap = TileMap(utils.MAP_FILE)
        self.simulator = Simulator(self.tilemap, self.max_seconds)

    def hundle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running=False
                # activer/désactiver le mode debug
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_p:
                self.debug = not self.debug
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                self.reset()

    def update(self, dt):
        if self.ia is None:
            self.read_keyboard()
        self.simulator.update(dt)
        if self.simulator.finished:
            pygame.display.set_caption(f"NeuroPac | partie terminée | score{self.simulator.pacman.score} | R pour rejouer")

    def draw(self):
        self.screen.clear()

        for y in range(self.tilemap.height):
            for x in range(self.tilemap.width):
                tile_id = self.tilemap.matrix[y][x]
                if tile_id != 0:
                    tile_image = self.tilemap.tiles.get(tile_id)
                    if tile_image:
                        pos_x = x* self.tilemap.tile_width*utils.ZOOM
                        pos_y = y*self.tilemap.tile_height*utils.ZOOM
                        self.screen.get_display().blit(tile_image,(pos_x, pos_y))
        for entity in self.simulator.entities:
            entity.draw(self.screen.get_display())
        self.hud.draw(self.screen.get_display(), self.simulator.pacman.score)
        if self.debug:
            debug.draw_walkable(self.screen.get_display(), self.tilemap)
            

    def reset(self):
        self.simulator.reset()
        pygame.display.set_caption(utils.WINDOW_TITLE)

    def quit(self):
        pygame.quit()

    def run(self):
        self.running = True
        while self.running:
            self.update(self.screen.get_deltatime())
            self.hundle_events()
            self.draw()
            self.screen.update()
        self.quit()