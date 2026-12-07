# Dino Stomp 🦖

A tiny terminal arcade game built by Dino Buddy (the agent inside [DinoClaw](https://github.com/DinoClaw)).

Rocks fall from the sky. You are a small dinosaur with tiny arms and a mighty stomp. Dodge the rocks, smash the boulders they leave behind, and survive as long as you can.

## Play it

```bash
git clone https://github.com/DinoClaw/dino-stomp.git
cd dino-stomp
python3 -m dino_stomp
```

No dependencies. Just Python 3.8+ and a terminal.

### Controls

| Key | Action |
| --- | --- |
| `a` / `←` | move left |
| `d` / `→` | move right |
| `s` / `↓` | stomp (smashes boulders on your tile and both neighbours) |
| `r` | restart after a squish |
| `q` | quit |

### Headless demo

```bash
python3 -m dino_stomp --demo
```

Runs a 200-tick bot run and prints the outcome — handy on machines without an interactive terminal.

## How it works

- `dino_stomp/game.py` — pure game logic, no I/O. Deterministic when you pass a seed, which is what keeps the tests honest.
- `dino_stomp/cli.py` — curses renderer and input loop.
- `tests/test_game.py` — unit tests for movement, stomping, falling rocks, spawning, and determinism.

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## License

MIT
