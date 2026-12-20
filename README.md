# LeetCode Problem Tracker

A one-page tracker for the NeetCode 150 with built-in spaced review. Check off a problem when you solve it, and it comes back on a schedule so you actually remember it.

## How it works

- **All 150 NeetCode problems**, grouped by category in NeetCode's roadmap order, linked to neetcode.io. There's a "Blind 75 only" filter.
- **Spaced review.** When you mark a problem solved, it comes back after **1, 3, 7, 14, then 30 days**. After the last one, it counts as mastered.
  - **✓ Reviewed**: you re-solved it, so it moves on to the next, longer gap (1 day → 3 days → 1 week …).
  - **Struggled (restart)**: starts the problem over from 1 day.
  - **Easy now, done**: during a review, if it's become easy, mark it mastered and stop reviewing it.
  - **Solved easily (no reviews)**, or **✓✓** in the list: you solved it alone and optimally, so it's mastered right away and never comes back.
  - Every click shows where the problem moved, with an **Undo** button for misclicks.
  - Rule of thumb: solved it easily → no reviews. Needed a hint → review until it's easy. Needed the solution → do all 5 and flag it.
- **Today panel.** It shows what's due (most overdue first, capped at 3 a day by default), your flagged problems, and the next new problem to try.
- **Flag (⚑)** any problem you want to keep practicing. Flagged problems stay in the Today panel until you unflag them.
- **Notes (✎)** for each problem: the key idea, mistakes you made, the complexity.
- **Add your own problems** in any category. **Reset all progress** is in Settings, with Undo.

## Using it: just open index.html

Double-click `index.html` to open it in **Chrome** (Edge, Brave, and Arc work too).

**The first time,** a bar at the top asks where to keep your save file. Click **Create a save file** and save `leetcode-progress.json` anywhere you like, for example your Documents folder or the tracker folder. From then on, every click is written to that file automatically. The line under the stats says *"Auto-saving to leetcode-progress.json on your computer."*

**When you come back another day,** Chrome may ask once per session whether the page can keep saving. Click **Resume saving**, then **Allow**. (If Chrome offers "Allow on every visit," choose that and it stops asking.)

**If you clear your browser history,** the page opens empty. Click **Open my save file**, pick `leetcode-progress.json`, and everything comes back. Your save file is never touched by clearing history.

Keep your save file outside any folder you push to GitHub, or leave it in the tracker folder: `.gitignore` keeps `leetcode-progress.json` out of the repo either way.

Other browsers (Safari, Firefox) can't write to a file this way. There, progress is saved in the browser, so use **Settings & backup → Export backup** now and then.

## Optional: the tracker.py app

If you'd rather not use a save file, run `python3 tracker.py` in this folder (on Windows: `python tracker.py`). It opens the tracker at `http://localhost:8765` and saves every click to `progress.json` in this folder, in any browser. It needs the terminal window to stay open while you use it.

## Optional: GitHub Pages

In the repo, go to **Settings → Pages**. Set **Source: Deploy from a branch**, **Branch: `main`**, folder **`/ (root)`**, then click **Save**. After about a minute it's live at `https://<your-username>.github.io/leetcode-problem-tracker/`. The save-file feature works there too. Anyone else who opens the link gets their own empty tracker and can't see yours.

## Suggested daily routine

1. Do the reviews in the Today panel. Re-solve each one from a blank file, without looking, in about 10 to 15 minutes.
2. Then do the "next new problem."
