# Reasoning Gym

Timed, adaptive practice for game-style cognitive ability assessments (the 4–6 minute numerical, verbal and logical reasoning games used in graduate and early-careers hiring), with a full mock assessment in the real format.

The app is one HTML file with no build step or dependencies. Open `practice/index.html` in a browser, or serve it:

```sh
cd practice && python -m http.server 8766
```

## Games

Six games in three areas. The rules, controls, timings and practice flow follow the official demo of each game in the six-game gamified assessment (checked against the demos in December 2026). The names and visual design are this app's own.

| Area | Game | Task | Test format |
|---|---|---|---|
| Numerical | Max Net | Move a net over a mostly empty 5×5 grid to cover the highest sum. Nets can be split or diagonal shapes and never rotate. Negatives appear at higher levels | 12 questions · 20 s each · 3 practice |
| Numerical | Falling Sum | See the queue of numbers, plan for 5 s, then steer a catcher (hold ← →) to collect only the falling numbers that sum to the target | 12 questions · 14 s each (including planning) · 3 practice |
| Verbal | Word Links | Swipe the word card right for almost the same, left for almost opposite, down for other | 15 questions · 6 s each · 4 practice |
| Verbal | Analogies | "A is to B as C is to …" with five options. Three +10 s boosts across the whole test (buttons or space bar) | 15 questions · 15 s each · 3 practice |
| Logical | Pipe Swap | Swap pipe pieces (never rotate) until the two fixed pipe ends connect. Grey squares are fixed | 10 questions · 20 s each · 3 practice |
| Logical | Shape Wheel | Rotate the wheel (drag or ← →) to the one position where every wheel shape sits next to an outer shape with the same shape or the same shading, but not both | 10 questions · 12 s each · 3 practice |

## Modes

- **Drill**: adaptive practice with feedback after every question (see below).
- **Test**: the real format. Instructions, then practice questions that must be answered correctly (a wrong or timed-out practice question is retried with the same puzzle), then the scored questions with a countdown per question and no feedback. Difficulty moves both ways: after each answer an ability estimate is updated (EAP under a 3-parameter logistic IRT model with a standard normal prior) and the next question is served at the nearest level. Results show correct answers, a sten (1–10) and a percentile.
- **Full assessment**: all six tests back to back (74 questions, about 30 minutes), with area and overall stens at the end.

Sten and percentile assume an average candidate sits at the middle of the difficulty range. They track your own progress; they are not compared with any real norm group, and the real tests' item banks and scoring aren't public.

## Drill difficulty

Five levels. The level only ever goes up:

- **Step up** after 2 correct in a row at the current level, or early on a fast correct answer (under half the time limit) that follows another correct answer, so a lucky quick guess can't move you up.
- **Wrong or timed-out answers** keep your level and only reset the streak.
- **Each session starts** one level below the previous session's highest level.

**Plateau detection.** A session is flagged as a plateau when its last 4 questions all stayed at one level without moving up. A drill is flagged across sessions when the last 3 sessions all peaked at the same level below 5. Home cards show the highest level reached in each recent session.

The thresholds are constants near the top of the script: `STEP_UP_STREAK`, `FAST`, `PLATEAU_RUN`. History (drills, tests and full assessments) is kept in the browser's `localStorage`.

## tools/mirror_page.py

Saves a single static page (HTML, CSS, JS, images and fonts) for offline viewing, rewrites root-relative paths, and strips the Google Tag Manager script. Mirrors are gitignored.

```sh
python -I tools/mirror_page.py <page_url> <out_dir>
```
