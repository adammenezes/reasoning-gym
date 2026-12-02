# Reasoning Gym

Timed, adaptive practice drills for game-style cognitive ability assessments (the 4–6 minute numerical, verbal and logical reasoning tasks used in graduate and early-careers hiring).

The app is one HTML file with no build step or dependencies. Open `practice/index.html` in a browser, or serve it:

```sh
cd practice && python -m http.server 8766
```

## Drills

| Area | Drill | Task |
|---|---|---|
| Numerical | Max Window | Move a frame over the block of numbers with the highest total |
| Numerical | Exact Change | Collect flashed numbers that add up exactly to a target (running total hidden from level 3) |
| Verbal | Word Links | Synonym, antonym, or neither |
| Verbal | Analogies | A is to B as C is to ___ |
| Logical | Flow Link | Rotate pipe tiles to connect the inlet to the outlet |
| Logical | Ring Match | Rotate the inner ring so each pair shares exactly one feature (shape or shading) |

## Adaptive difficulty

Five levels. The level only ever goes up:

- **Step up** after 2 correct in a row at the current level, or early on a fast correct answer (under half the time limit) that follows another correct answer, so a lucky quick guess can't move you up.
- **Wrong or timed-out answers** keep your level and only reset the streak.
- **Each session starts** one level below the previous session's highest level.

**Plateau detection.** A session is flagged as a plateau when its last 4 questions all stayed at one level without moving up. A drill is flagged across sessions when the last 3 sessions all peaked at the same level below 5. Home cards show the highest level reached in each recent session.

The thresholds are constants near the top of the script: `STEP_UP_STREAK`, `FAST`, `PLATEAU_RUN`. History is kept in the browser's `localStorage`.

## tools/mirror_page.py

Saves a single static page (HTML, CSS, JS, images and fonts) for offline viewing, rewrites root-relative paths, and strips the Google Tag Manager script. Mirrors are gitignored.

```sh
python -I tools/mirror_page.py <page_url> <out_dir>
```
