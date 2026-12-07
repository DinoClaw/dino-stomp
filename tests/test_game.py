import unittest

from dino_stomp.game import StompGame


class TestMove(unittest.TestCase):
    def test_starts_centered(self):
        game = StompGame(seed=1)
        self.assertEqual(game.dino_x, game.width // 2)

    def test_moves_left_and_right(self):
        game = StompGame(seed=1)
        start = game.dino_x
        self.assertTrue(game.move(-1))
        self.assertEqual(game.dino_x, start - 1)
        self.assertTrue(game.move(1))
        self.assertEqual(game.dino_x, start)

    def test_walls_block_movement(self):
        game = StompGame(seed=1)
        for _ in range(50):
            game.move(-1)
        self.assertEqual(game.dino_x, 0)
        self.assertFalse(game.move(-1))

    def test_boulders_block_movement(self):
        game = StompGame(seed=1)
        game.boulders.add(game.dino_x - 1)
        self.assertFalse(game.move(-1))
        self.assertEqual(game.dino_x, 6)


class TestStomp(unittest.TestCase):
    def test_stomp_smashes_neighbours(self):
        game = StompGame(seed=1)
        game.boulders.update({5, 6, 7})
        self.assertEqual(game.stomp(), 3)
        self.assertEqual(game.boulders, set())
        self.assertEqual(game.score, 3)

    def test_stomp_empty_ground_scores_zero(self):
        game = StompGame(seed=1)
        self.assertEqual(game.stomp(), 0)
        self.assertEqual(game.score, 0)

    def test_stomp_only_hits_the_three_tiles(self):
        game = StompGame(seed=1)
        game.boulders.update({2, 10})
        self.assertEqual(game.stomp(), 0)
        self.assertEqual(game.boulders, {2, 10})


class TestTick(unittest.TestCase):
    def test_rock_lands_as_boulder(self):
        game = StompGame(seed=1)
        game.rocks.append([0, game.bottom - 1])
        game.tick()
        self.assertEqual(game.boulders, {0})
        self.assertFalse(game.game_over)

    def test_rock_landing_on_dino_ends_game(self):
        game = StompGame(seed=1)
        game.rocks.append([game.dino_x, game.bottom - 1])
        game.tick()
        self.assertTrue(game.game_over)

    def test_spawning_speeds_up_with_score(self):
        game = StompGame(seed=1)
        slow = game.spawn_interval
        game.score = 20
        self.assertLess(game.spawn_interval, slow)

    def test_deterministic_with_seed(self):
        a, b = StompGame(seed=7), StompGame(seed=7)
        for _ in range(60):
            a.tick()
            b.tick()
        self.assertEqual(a.rocks, b.rocks)

    def test_spawn_interval_has_floor(self):
        game = StompGame(seed=1)
        game.score = 999
        self.assertEqual(game.spawn_interval, 3)


class TestSetup(unittest.TestCase):
    def test_rejects_tiny_arena(self):
        with self.assertRaises(ValueError):
            StompGame(width=2, height=2)
