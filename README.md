# Hotelling Style Question

A simulation of a three-player sequential location game on a unit interval, inspired by [Hotelling's Law](https://en.wikipedia.org/wiki/Hotelling%27s_law).

## The Problem

Three players place markers sequentially on a line from 0 to 1. Each player "owns" the portion of the line closest to their marker (splitting the midpoints with neighbors). All players act rationally to maximize their share.

**Question:** Where should Player 1 place their marker to guarantee the highest possible share of the line, knowing that Players 2 and 3 will respond optimally?

## How It Works

The simulation discretizes the [0, 1] interval into `divisions` equal steps and uses backward induction:

1. **Player 3** — given the positions of Players 1 and 2, picks the position that maximizes their share among the three regions: left of P1, between P1 and P2, or right of P2.
2. **Player 2** — given Player 1's position, picks the position that maximizes their share assuming Player 3 responds optimally.
3. **Player 1** — the simulation sweeps all possible starting positions and computes the guaranteed share for each, accounting for both Players 2 and 3 playing optimally.

The result is plotted as a graph of Player 1's position vs. their guaranteed share of the line.

## Usage

```python
from task import main

trend, data = main(divisions=1000)
```

- `divisions` — the number of discrete steps on the [0, 1] interval. Higher values give finer resolution.
- `trend` — list of Player 1's guaranteed share for each starting position.
- `data` — list of `[p1, p2, p3, space]` records for every scenario evaluated.

Running the script directly will execute with `divisions=1000` and print the results:

```bash
python task.py
```

## Output

A matplotlib plot showing Player 1's guaranteed share as a function of their initial position. The peak of the curve is the optimal first-mover position.

## Dependencies

- Python 3.10+
- `matplotlib`

Install dependencies:

```bash
pip install matplotlib
```
