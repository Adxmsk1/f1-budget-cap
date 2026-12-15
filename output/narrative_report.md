# The F1 budget cap, 2014 to 2026

### Data from the Jolpica F1 API

In 2021 Formula 1 capped team spending at $145m, falling to $135m by 2023, to stop the richest teams from simply
outspending everyone else. Mercedes had just won seven constructors' championships in a row. Six seasons later, the
cap has made the title fights closer on average and spread race wins across more teams, but it has done very little
for the teams at the back of the grid.

## Title fights

This table shows the points gap between the champion and the runner-up in the constructors' championship.

| Era | Avg margin | Range |
|---|---|---|
| Before the cap (2014-2020) | 226.7 pts | 84 (2018) to 297 (2016) |
| Under the cap (2021-2026) | 199.3 pts | 14 (2024) to **451 (2023)** |

The average margin came down, although the range got wider. 2023 is the most one-sided season in the whole dataset,
and Red Bull's 451-point margin that year is bigger than any of Mercedes' winning margins. At the other end, 2021 and
2024 were the two closest title fights (28 and 14 points). So a team can still dominate a single season under the cap,
but nobody has dominated for several years in a row the way Mercedes did.

## How concentrated the points are

To measure how concentrated the points are, I used the Herfindahl-Hirschman Index (HHI), which competition regulators
use for market concentration, on each team's share of the points. It fell from 2,160 before the cap to 2,041 after,
which still counts as "moderately concentrated" (1,500 to 2,500) by US antitrust standards. With ten teams of very
different budgets, F1 was never likely to look like an evenly split market.

The number of different teams winning a race is easier to read. It went from 2.7 a season before the cap to 3.3 after,
and three of the six cap seasons (2021, 2024 and 2026) had four different winners, which happened only once before the
cap, in 2020.

## McLaren

McLaren finished 9th in the constructors' championship in 2015 and 2017, the worst seasons in the team's history, and
won it in 2024 and 2025, their first titles since 1998. No other team has improved as much since the cap came in.

## The back of the grid

The gap between the best and worst team's points, as a share of the leader's total, has stayed between 96% and 100%
in every season, before and after the cap. The cap has tightened things at the front without closing the gap to the
back, probably because $135m still buys a much better car than the smallest teams can build, even if it stops the
biggest spender pulling away from the next biggest.

## Pit crews

I compared average stop times by team under the cap, using stops of under 60 seconds only (anything longer is a
penalty or a repair). Mercedes (23.88s), Ferrari (23.89s) and RB (23.90s) are the quickest, and Haas (25.71s) and
Cadillac (26.10s, new for 2026) are the slowest. The order roughly follows the championship table, with some
exceptions, so a team that is quick in the pits isn't always quick on track.

## Data

Everything comes from the [Jolpica F1 API](https://github.com/jolpica/jolpica-f1) (`api.jolpi.ca`): every race result,
qualifying session, pit stop and final standing from 2014 up to the current 2026 season, which has not finished yet.
Column details are in `data/processed/data_dictionary.md`.
