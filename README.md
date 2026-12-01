# Bible Lit 2027

The Bible Lit 2027 participant app for Victory University, Victory Point (Springfield, MA), with Dr. David Eadie, Sr.

*Read it. Understand it. Live it.*

## How it's built
- `index.html` is the app; it is generated. Edit `src/template.html`, then run `python3 src/build.py`.
- `src/weeks.json` holds the 52-week plan from the Participant Guide (titles, dates, daily readings, "Watch for").
- `notes/wN.json` holds each week's study notes, carried over from the Thinkific course.
- Settings at the top of the script in `src/template.html`: `EPISODES` (unlisted YouTube links by week), `GUIDE`, `ZOOM`, `GROUP`. Week 1 opens Monday, Jan 4, 2027.
- `sw.js` makes the app installable and usable offline. Bump `VERSION` in it with every update.
- Participant progress is stored only in each person's browser (no accounts, no server).
