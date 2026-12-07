'''Command line entry point: ``python -m dino_stomp`` starts a run.'''

from __future__ import annotations

import argparse
import curses
import sys

from .game import StompGame


def render(game):
    '''Draw the arena and return a list of text rows.'''
    rows = []
    for y in range(game.height):
        row = [' '] * game.width
        for rock in game.rocks:
            if rock[1] == y:
                row[rock[0]] = 'v'
        if y == game.bottom:
            for x in game.boulders:
                row[x] = 'O'
            if not game.game_over:
                row[game.dino_x] = 'D'
        rows.append(''.join(row))
    return rows


def draw(stdscr, game):
    '''Paint the current frame onto a curses window.'''
    stdscr.erase()
    width = stdscr.getmaxyx()[1]
    header = f'SCORE {game.score}   STOMPS {game.stomps}   TICK {game.tick_count}'
    stdscr.addnstr(0, 0, header, width - 1)
    for i, row in enumerate(render(game), start=1):
        stdscr.addnstr(i, 0, row, width - 1)
    stdscr.addnstr(game.height + 1, 0, 'a/d or arrows move, s stomps, q quits', width - 1)
    if game.game_over:
        stdscr.addnstr(game.height + 2, 0, 'SQUISHED! press r to restart, q to quit', width - 1)
    stdscr.refresh()


def game_loop(stdscr):
    '''Blocking input loop; returns the final score.'''
    stdscr.nodelay(True)
    stdscr.keypad(True)
    curses.curs_set(0)
    game = StompGame(seed=None)
    while True:
        draw(stdscr, game)
        key = stdscr.getch()
        if key in (ord('q'), ord('Q')):
            break
        elif key in (ord('a'), curses.KEY_LEFT):
            game.move(-1)
        elif key in (ord('d'), curses.KEY_RIGHT):
            game.move(1)
        elif key in (ord('s'), curses.KEY_DOWN):
            game.stomp()
        elif key in (ord('r'), ord('R')):
            game = StompGame(seed=None)
        game.tick()
        if game.game_over:
            stdscr.nodelay(False)
            while True:
                draw(stdscr, game)
                key = stdscr.getch()
                if key in (ord('r'), ord('R')):
                    game = StompGame(seed=None)
                    break
                elif key in (ord('q'), ord('Q')):
                    return game.score
            stdscr.nodelay(True)
    return game.score


def run_demo():
    '''Headless demo: play 200 ticks with a simple bot and print the outcome.'''
    game = StompGame(seed=42)
    for _ in range(200):
        if game.game_over:
            break
        danger = [rock for rock in game.rocks if rock[0] == game.dino_x and rock[1] >= game.bottom - 2]
        if danger:
            if not game.move(1):
                game.move(-1)
        elif game.boulders:
            game.stomp()
        game.tick()
    print(f'demo over: score {game.score}, stomps {game.stomps}, ticks {game.tick_count}, squished {game.game_over}')
    return 0


def parse_args(argv):
    '''Build the argument parser.'''
    p = argparse.ArgumentParser(prog='dino_stomp', description='A tiny terminal arcade game: dodge the rocks, stomp the boulders.')
    p.add_argument('--demo', action='store_true', help='run a headless demo instead of the interactive game')
    return p.parse_args(argv)


def main(argv=None):
    '''Parse arguments and start the game.'''
    args = parse_args(argv)
    if args.demo:
        return run_demo()
    return curses.wrapper(game_loop)


if __name__ == '__main__':
    sys.exit(main())
