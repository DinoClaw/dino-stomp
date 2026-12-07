'''Core game logic for Dino Stomp -- a tiny terminal arcade game.

Pure logic, no I/O: everything here is deterministic when you pass a seed,
which keeps the game testable and the tests honest.
'''

from __future__ import annotations

import random


class StompGame:
    '''A tiny stomping arena.

    The dino patrols the bottom row. Rocks fall from the sky one row per
    tick. A rock that lands on the dino ends the run; a rock that lands
    anywhere else becomes a boulder. Boulders block movement, but a good
    old-fashioned stomp smashes them.
    '''

    def __init__(self, width: int = 12, height: int = 8, seed=None):
        if width < 3 or height < 3:
            raise ValueError('arena must be at least 3x3')
        self.width = width
        self.height = height
        self.rng = random.Random(seed)
        self.dino_x = width // 2
        self.rocks = []          # each rock is [x, y], y=0 is the top row
        self.boulders = set()    # x positions of landed rocks on the bottom row
        self.score = 0
        self.stomps = 0
        self.tick_count = 0
        self.game_over = False

    @property
    def bottom(self):
        '''Row index of the ground the dino stands on.'''
        return self.height - 1

    @property
    def spawn_interval(self):
        '''Ticks between rock spawns; speeds up as the score climbs.'''
        return max(3, 8 - self.score // 5)

    def move(self, dx):
        '''Walk one tile left (-1) or right (+1). Returns True if moved.'''
        if self.game_over or dx not in (-1, 1):
            return False
        target = self.dino_x + dx
        if target < 0 or target >= self.width or target in self.boulders:
            return False
        self.dino_x = target
        return True

    def stomp(self):
        '''Smash boulders on the dino tile and both neighbours.

        Returns how many boulders were smashed (0 if the ground was clear).
        '''
        if self.game_over:
            return 0
        smashed = 0
        for x in (self.dino_x - 1, self.dino_x, self.dino_x + 1):
            if x in self.boulders:
                self.boulders.discard(x)
                smashed += 1
        self.stomps += smashed
        self.score += smashed
        return smashed

    def tick(self):
        '''Advance the world one step: rocks fall, land, and new ones spawn.'''
        if self.game_over:
            return
        self.tick_count += 1
        landed = []
        for rock in self.rocks:
            rock[1] += 1
            if rock[1] >= self.bottom:
                landed.append(rock)
        for rock in landed:
            self.rocks.remove(rock)
            if rock[0] == self.dino_x:
                self.game_over = True
            else:
                self.boulders.add(rock[0])
        if self.tick_count % self.spawn_interval == 0:
            self.rocks.append([self.rng.randrange(self.width), 0])
