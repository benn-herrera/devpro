# [Plugins](../../PROJECT_DOCS/SPEC/deployed-surfaces/plugins.md)

**CODE:** `devpro/definitions/skills/kbase.py` states the `.index/` rule as the skill's own, in two
places.

- *KB metadata goes through kbase* gains a second paragraph, after the one on statement markers:

  ```
  `.index/` holds kbase's own records, and kbase's tooling owns it entirely: never read or write
  anything under it yourself, by any means. Testing that a path there exists, as the probes do, is
  the one look allowed.
  ```

- *Locate the KB*: the probe paragraph's closing clause "since any other look into `.index/` can be
  refused" becomes "since any other look into `.index/` reads it, which *KB metadata goes through
  kbase* rules out". Rendered, the paragraph's middle reads:

  ```
  Each probe tests only that
  `.index/` exists, never what it holds: run each as
  `test -f <dir>/entry-point.md && test -d <dir>/.index`, `<dir>` being `./kb-root` or `.`, since any
  other look into `.index/` reads it, which *KB metadata goes through kbase* rules out. Do not search
  the tree for a KB — section directories carry their own `entry-point.md`, and a search finds the
  wrong one.
  ```

- `git grep -n -F 'can be refused' -- devpro/definitions` returns `devpro/definitions/skills/kbase.py:40`
  alone, and nothing after the change.

**TEST:** none. Two sentences of rendered prose change, and no test reads them; a test pinning
them would fail on their rewording alone.

