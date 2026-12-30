from collections import deque

import utils
from movable import DIRECTIONS


class Ia_gloutonne:
    def __init__(self, seed=None):
        pass

    def action(self, vue):
        matrix = vue["matrix"]
        height, width = len(matrix), len(matrix[0])
        start = (vue["col"], vue["row"])
        queue = deque([(start, None)])
        seen = {start}                       
        while queue:
            (col, row), first_move = queue.popleft()


            if first_move is not None and matrix[row][col] in (utils.GOMME_TILE, utils.SPECIAL_TILE):
                return first_move           

            for direction, (dx, dy) in DIRECTIONS.items():
                nxt = (col + dx, row + dy)
                c, r = nxt
                if nxt in seen or not (0 <= c < width and 0 <= r < height):
                    continue
                if matrix[r][c] not in utils.WALKABLE_TILES:
                    continue                 
                seen.add(nxt)


                queue.append((nxt, first_move or direction))

        return vue["direction"]     