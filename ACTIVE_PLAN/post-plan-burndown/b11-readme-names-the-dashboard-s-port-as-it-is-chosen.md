# B11 README names the dashboard's port as it is chosen

Lifetime: shipped. Rating: mechanical. Seat: `devpro:tech-writer`. Covers R25's README part.

Scope: `README.md:177`. "the system picks a free one unless `--port` names one" becomes the order
the dashboard follows:

1. the port `--port` names;
2. else the earlier dashboard's port where it is free;
3. else a free one.

Facts: `git grep -n 'picks a free one' -- README.md` answers :177 alone.

Tests pinning it: none. Done-line: `just check-links` (under 1s).
