"""The index the dashboard's profiler view serves, and the traces feed its rows are drawn from."""

from pathlib import Path

from ..read import dispatches, joined_sessions, read_sessions, review_fanouts, session_harness, store_directories
from ..values import Json, _round_half_up, first_stamp
from .presentation import AGENT_PREFIX_LINE, AGENT_PREFIX_MARK, band_fills, models_in, project_fills, strict_fill


def traces_feed(directory: Path | str) -> list[Json]:
    """The feed `/api/traces` answers, the index's rows' one source: one JSON entry per recorded
    session, in the order the index draws them.

    A session's entry carries its harness, its id, the models its records name, its record count, the
    count of the dispatched agents it holds, its first and last moments as epoch milliseconds and its
    span in seconds, and — where an opencode record names a dispatcher for it — that dispatcher's
    session id and the dispatching call's name, the two halves `dispatches` holds; an entry so
    dispatched follows its dispatcher's, so the feed is in the order the index draws the rows. A store
    the exact names find and cannot read raises out of here: the answer is the handler's failed
    request, not an entry. Where the feed holds no session, it is one `{stores: <count>}` entry: the
    stores the exact names read, none of which held a record to draw — the count a zero-record store
    renders, which no session would otherwise tell apart from a tree with no store at all. This is the
    schema's one definition: the index's own script renders the rows from exactly these keys."""
    sessions = read_sessions(directory)
    dispatched = dispatches(sessions)
    verdicts = review_fanouts(sessions, dispatched)
    joined = {session["id"]: session for session in joined_sessions(sessions)}
    children: dict[str, list[Json]] = {}
    for session in sessions:
        if session["id"] in dispatched:
            children.setdefault(dispatched[session["id"]][0], []).append(session)
    entries = []
    for session in sorted(
        (session for session in sessions if session["id"] not in dispatched), key=lambda session: session["first"]
    ):
        entries.append(
            _feed_entry(
                joined[session["id"]],
                dispatched.get(session["id"]),
                len(children.get(session["id"], ())),
                any(verdicts.get(child["id"]) for child in children.get(session["id"], ())),
            )
        )
        for child in sorted(children.get(session["id"], ()), key=lambda session: session["first"]):
            entries.append(_feed_entry(joined[child["id"]], dispatched.get(child["id"])))
    if not entries:
        return [{"stores": len(store_directories(directory))}]
    return entries


def _feed_entry(
    session: Json, dispatcher: tuple[str, str, str | None] | None, agents: int = 0, unreviewed: bool = False
) -> Json:
    """One session's entry in the feed: `agents` the count of the sessions `dispatcher` and its
    siblings name as children, `dispatcher` itself left out where none dispatched the session,
    `unreviewed` where one of those children is a fan-out its trace records no review before its
    first dispatch for, and the stamp's `plan` and `directives`, `null` where the session's records
    carry none. The count is the count the index's column sorts on, the mark standing beside it."""
    stamp = first_stamp(session["records"])
    entry = {
        "harness": session_harness(session),
        "id": session["id"],
        "models": models_in(session["records"]),
        "records": len(session["records"]),
        "agents": agents,
        "first": int(session["first"]),
        "last": int(session["last"]),
        "span": _round_half_up((session["last"] - session["first"]) / 1000),
        "plan": stamp.get("plan"),
        "directives": stamp.get("directives"),
        "unreviewed": unreviewed,
    }
    if dispatcher:
        dispatcher_session, name, tool = dispatcher
        entry["dispatcher"] = {"session": dispatcher_session, "name": name, "tool": tool}
    return entry


def index_html(project: str) -> str:
    """The index of record files, static: its page file carries no row, and its script renders them
    from the feed `/api/traces` answers (`traces_feed`) — the board's pattern, the payload consumed
    client-side. The rows' order and their dispatcher grouping are the feed's.

    The index carries the presentation layer and names no view of its own: opened on its own it
    stands beside no board, so the deco — the nav, the frame band and the decoration's script, which
    holds the one notation the page's script calls — is the template's own text, the nav opening on the
    project's name, and the band filled with none of its per-page facts (the index carrying no legend,
    no dispatcher and no way back), and the two carriage marks left standing — filled by the serve
    path with their links (`served_page`), its one consumer, since no file flow writes the index.
    The script's mark is the one prefix line, `AGENT_PREFIX_LINE`, filled here; the nav's opening slot
    and the title carry the project's name, the caller's."""
    return strict_fill(
        INDEX.replace(AGENT_PREFIX_MARK, AGENT_PREFIX_LINE),
        {**project_fills(project), **band_fills(dispatcher=None, return_to=None, legend=False)},
    )


# The index's template: static. The rows' table is the one the template's own script fills (the feed
# `/api/traces` as its payload), and that script's read of the feed is what the page's body carries;
# the script is the template's own text, as the deco is, and served under the pages' policy.
# `<!--LAYER-->` and `<!--DECO-->` stand in the template, as they do on a page, and the serve path
# fills them with their links (`served_page`) — the render's own carrier for a page being the layer's
# text, and no index being written as a file. The three band
# marks are the last thing before the body's own content, their text no stylesheet's.
# A harness's dot wears its brand color, which the layer holds as `--harness-<name>` — the site's
# color rather than the page's, the page's rule only naming the variable. The dots are the only
# brand-marked part of a row, and a dot's class is the name the feed's entry carries where the
# script's `HARNESSES` holds that harness.
INDEX = """<!doctype html>
<html lang="en">
<meta charset="utf-8">
<title><!--PROJECT_TITLE-->: devpro profiler sessions</title>
<!--DECO-->
<!--LAYER-->
<style>
main { padding: 1rem; }
h1 { font-size: 1.1rem; font-weight: 600; margin: 0 0 0.5rem; }
main { overflow-x: auto; }
table { border-collapse: collapse; table-layout: fixed; }
th, td { text-align: left; padding: 0.4rem 1rem 0.4rem 0; border-bottom: 1px solid var(--line); vertical-align: top; }
th { font-weight: 600; color: var(--muted); font-size: 0.85rem; overflow-wrap: anywhere; }
td { overflow-wrap: anywhere; }
a { color: var(--fg); }
a:hover, a:focus-visible { color: var(--accent); }
tr:nth-child(odd) td { background: var(--zebra); }
td small { color: var(--muted); }
tr td:first-child.child { border-left: 3px solid var(--accent); }
tr td:first-child.child + td { padding-left: 2.4rem; }
/* Each column's width, declared once as a custom property on the table, in the header's own order —
   one per `<th>` below — and the table's floor is the header's cell count: the script's full-width
   row spans that many (`wideRow`). The fixed layout gives each column its width and measures no
   cell's content, so header and body stand in the same columns; a viewport narrower than the floor
   overruns it and `main` scrolls the table. */
table { --widths: 7.5rem 32ch 12rem 8rem 8rem 15rem 7rem 16rem 11rem; min-width: calc(nth(var(--widths), 1) + nth(var(--widths), 2) + nth(var(--widths), 3) + nth(var(--widths), 4) + nth(var(--widths), 5) + nth(var(--widths), 6) + nth(var(--widths), 7) + nth(var(--widths), 8) + nth(var(--widths), 9)); }
.col-harness { width: nth(var(--widths), 1); }
.col-session { width: nth(var(--widths), 2); }
.col-model { width: nth(var(--widths), 3); }
.col-records { width: nth(var(--widths), 4); }
.col-agents { width: nth(var(--widths), 5); }
.col-one { width: nth(var(--widths), 6); }
.col-span { width: nth(var(--widths), 7); }
.col-plan { width: nth(var(--widths), 8); }
.col-directives { width: nth(var(--widths), 9); }
/* The plan cell's title is cut to its column, its ellipsis the cell's own; the whole stands in its
   `title`, as does the digest's. The digest is one machine token, so it does not wrap. */
.col-plan { white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.col-directives { white-space: nowrap; font-family: var(--mono); }
/* A session's id and the agent that dispatched it stand on one line, the child's indent inside the
   column; the model cell's list may wrap. */
.col-session, .col-session a, .col-session small { white-space: nowrap; }
.col-session small { margin-left: 0.4rem; }
/* The first-to-last cell's line never wraps: its column is wide enough for the longest pair the data
   produces, and a narrower viewport keeps the column and lets the table overrun it, rather than
   folding the line. */
.moments { white-space: nowrap; }
.harness { width: 9px; height: 9px; border-radius: 50%; display: inline-block; margin-right: 7px; }
.harness.opencode { background: var(--harness-opencode); }
.harness.claude { background: var(--harness-claude); }
.harness.a0lite { background: var(--harness-a0lite); }
.controls { display: flex; gap: 1rem; margin: 0 0 0.6rem; font-size: 0.9rem; color: var(--muted); }
.sort { font: inherit; padding: 0; border: 0; background: none; color: inherit; cursor: pointer; }
.sort:hover, .sort:focus-visible { color: var(--accent); }
th[aria-sort="ascending"] .sort::after { content: " ▲"; }
th[aria-sort="descending"] .sort::after { content: " ▼"; }
.notice { color: var(--fg); border-left: 3px solid var(--c0); padding: 0.3rem 0 0.3rem 0.6rem; margin: 0 0 0.6rem; }
</style>
<nav class="site-nav scanlines"><!--PROJECT--><span class="views"><a class="view" href="/board/">kanban</a><a class="view active" href="/profiler/" aria-current="page">profiler</a></span><span class="nav-server">
  <span class="dot"></span>
  <span id="connection" role="status" aria-labelledby="connection"></span>
  <button id="stop" class="nav-stop" type="button">Stop</button>
</span><span class="brand">devpro</span></nav>
<div class="frame-band scanlines"><!--LEGEND--><!--DISPATCHED--><!--RETURN--></div>
<main>
<h1>Sessions</h1>
<div class="controls">
<label><input type="checkbox" id="child-rows" name="child-rows" value="on"> child rows</label>
<label><input type="checkbox" id="harness-claude" name="harness" value="claude" checked> claude</label>
<label><input type="checkbox" id="harness-opencode" name="harness" value="opencode" checked> opencode</label>
<label><input type="checkbox" id="harness-a0lite" name="harness" value="a0lite" checked> a0lite</label>
</div>
<p id="notice" class="notice" role="alert" hidden></p>
<table>
<thead><tr><th class="col-harness">harness</th><th class="col-session">session</th><th class="col-model">model</th><th class="col-records" aria-sort="none"><button type="button" class="sort" data-sort="records">records</button></th><th class="col-agents" aria-sort="none"><button type="button" class="sort" data-sort="agents">dispatched agents</button></th><th class="col-one" aria-sort="none"><button type="button" class="sort" data-sort="first">first to last</button></th><th class="col-span" aria-sort="none"><button type="button" class="sort" data-sort="span">span</button></th><th class="col-plan">plan</th><th class="col-directives">directives</th></tr></thead>
<tbody id="rows"></tbody>
</table>
</main>
<script>
'use strict';
// The index's rows, rendered from the feed the server answers — the board's pattern, the payload
// consumed client-side. One feed entry per session, in the order the index draws them. A session
// dispatched by another is drawn under its dispatcher, its dispatcher's row carrying the count of the
// children beneath it. The moments are epoch
// milliseconds and become the row's `<time>` elements, drawn local at birth — the reader's clock,
// 24-hour. Reads the entry's own keys and nothing else: `harness`, `id`, `models`,
// `records`, `agents`, `first`, `last`, `span`, `plan`, `directives`, `unreviewed`, `dispatcher`, and
// `stores` on a feed that drew nothing, naming how many stores the exact names read. The page's body is
// wrapped: the controls' state and the sort in force live in the page's URL, and the helpers for
// them are the page's own.
(() => {
const FEED = '/api/traces';
const PAGE = '/page/';
/*AGENT_PREFIX*/
const AGENT_TOOL = 'Agent';
// The moments' and durations' one notation, the deco's global (`devproFormat`): this page carries no
// formatter of its own.
const { localDay, clock, dur } = globalThis.devproFormat;
// The harnesses the controls carry a box for, in the page's own order: a box's id is this name
// behind `harness-`, and a row's dot classes it where the harness is one of these — the feed's name,
// the controls' boxes and the style block's rules changing together.
const HARNESSES = ['claude', 'opencode', 'a0lite'];

const el = (tag, text, className) => {
  const node = document.createElement(tag);
  if (text !== undefined) node.textContent = text;
  if (className) node.className = className;
  return node;
};

// A session id, as a link to its page — the page's own query carried along, so the controls' state
// and the sort in force survive the drill-down and the reader's way back.
const link = (id) => {
  const anchor = el('a', id);
  anchor.href = PAGE + encodeURIComponent(id) + location.search;
  return anchor;
};

// A moment as the index draws one, local at birth: its text the reading this script writes — there
// is no second pass to correct it, so a page whose script does not run carries no moment — the
// machine form in the `<time>` element's `datetime`.
const moment = (ms, text) => {
  const node = el('time', text);
  node.setAttribute('datetime', new Date(ms).toISOString());
  return node;
};

// The two moments' cell: the first end carries its date whole beside its time, the second its time
// only — the clock's being 24-hour makes a span across midnight plain by the numbers, no branch to
// state.
const moments = (session) => {
  const [first, last] = [new Date(session.first), new Date(session.last)];
  const cell = el('span', undefined, 'moments');
  cell.append(
    moment(session.first, localDay(first) + ' ' + clock(first)),
    ' to ',
    moment(session.last, clock(last)),
  );
  return cell;
};

// A text cut to its budget, its last character the ellipsis where it overruns: this script's own
// helper, the session page carrying the same one in its own script — the scripts' IIFEs share
// nothing, the deco's one global aside.
const clip = (t, n) => (t.length > n ? t.slice(0, n - 1) + '…' : t);

// A stamp field's cell, where the session is stamped: `plan` cut to PLAN_CHARS with its ellipsis,
// `directives` the digest's first DIGEST_CHARS characters — the whole in either cell's `title`, and
// nothing where the feed carries `null`, a session the records stamp nothing onto.
const PLAN_CHARS = 40, DIGEST_CHARS = 12;
const stampCell = (value, chars, className) => {
  const cell = el('td', value ? (chars ? clip(value, chars) : value) : '', className);
  if (value) cell.title = value;
  return cell;
};

// One row: a dispatcher's carries the count of the children the feed holds in the agents column; a
// child's carries the class `child` on its first cell — the harness cell, where the rule at the row's
// left edge and the session cell's indent are drawn from — and names after its id the call that
// dispatched it, no lead-in: the indent, the rule and its tone mark it a child. Both carry the
// harness with its mark where the page holds one, their own count, moments and span. A row's sort
// keys are the entry's own: the dispatched-agent count, the record count, the first moment and the
// span.
const row = ({ session, dispatched, children = 0 }) => {
  const tr = el('tr');
  tr.setAttribute('data-records', String(session.records));
  tr.setAttribute('data-first', String(session.first));
  tr.setAttribute('data-span', String(session.span));
  const harness = el('td', undefined, dispatched ? 'col-harness child' : 'col-harness');
  const mark = HARNESSES.includes(session.harness) ? session.harness : '';
  harness.append(el('span', undefined, ('harness ' + mark).trim()), session.harness);
  const id = el('td', undefined, 'col-session');
  id.title = session.id;
  id.append(link(session.id));
  if (dispatched) {
    const shown = dispatched.tool === AGENT_TOOL ? dispatched.name.replace(AGENT_PREFIX, '') : dispatched.name;
    id.append(' ', el('small', shown));
  }
  const window = el('td', undefined, 'col-one');
  window.append(moments(session));
  const count = session.agents === 1 ? '1 agent' : session.agents + ' agents';
  // The fan-out mark stands after the count, in the same cell: the count the column sorts on stays
  // the count, and the flat table gains no second row level for it.
  const agents = el('td', session.agents ? count : '', 'col-agents');
  if (session.unreviewed) agents.append(' ', el('span', 'unreviewed fan-out', 'mark'));
  tr.append(
    harness,
    id,
    el('td', session.models.join(', '), 'col-model'),
    el('td', session.records + ' records', 'col-records'),
    agents,
    window,
    el('td', dur(session.span * 1000), 'col-span'),
    stampCell(session.plan, PLAN_CHARS, 'col-plan'),
    stampCell(session.directives, DIGEST_CHARS, 'col-directives'),
  );
  return tr;
};

// A full-width row: a store's name where the feed could not read it, or the table's own reading where
// it draws no session.
const wideRow = (text) => {
  const cell = el('td', text);
  // The header-cell count is the table's one count: the floor's terms and this span derive from it.
  cell.colSpan = document.querySelectorAll('table thead th').length;
  const tr = el('tr');
  tr.append(cell);
  return tr;
};
// The no-records reading, which names which state the page stands in — a store held sessions and the
// controls hid them, stores stand and none held a record, or the tree holds no store at all. The
// count the feed states is the stores it found, so a tree holding stores that recorded nothing reads
// differently from one holding none.
const empty = (held_count, store_count) => {
  if (held_count) return wideRow('No sessions shown: the controls hide every session the feed holds.');
  if (store_count) return wideRow('No sessions recorded yet: the stores hold no record to draw.');
  return wideRow('No session store found yet: run a session with the hook installed.');
};

// What the page holds: every session the feed drew, in the feed's order, each with its children
// counted and the call that dispatched it where one did. The controls read this, and a control's
// change redraws the table from it rather than fetching the feed again.
let held = [];
let found = 0; // the stores the feed found, where it drew no session to say so itself

// The column the table stands sorted on, and the order it stands in, read off the head that marks it:
// the `<th>`'s `aria-sort` is where a table's sort belongs, and a sort is the page's whether a press
// set it or the URL the page opened at did.
const sorted = () => {
  for (const head of document.querySelectorAll('.sort')) {
    const cell = head.closest('th');
    const state = cell ? cell.getAttribute('aria-sort') : null;
    if (state === 'ascending' || state === 'descending') return { key: head.dataset.sort, descending: state === 'descending' };
  }
  return null;
};

// A session the page hides: the child-rows control takes every dispatched session out, and each
// harness's control its own sessions — a harness the controls carry no box for is visible, since no
// control can hide it. A dispatcher is never hidden by a control: it keeps its row, and its count
// names the agents the feed holds rather than the rows on screen. The harness pair is two boxes and
// hides by the harness alone: a claude session an opencode dispatch named as its child is the
// feed's child, which the child-rows control alone hides, and its own harness's box hides it beside.
const hides = (session) => {
  if (session.dispatcher && !document.getElementById('child-rows').checked) return true;
  if (!HARNESSES.includes(session.harness)) return false;
  return !document.getElementById('harness-' + session.harness).checked;
};

// The table from what the page holds: the feed's order, or the sorted order where a head marks the
// table sorted, each dispatcher's row followed by its own visible children. A dispatcher's count is
// the agents the feed holds beneath it, whether or not the page is showing them; an empty table
// reads as which state the page stands in (`empty`).
const draw = () => {
  const visible = held.filter((session) => !hides(session));
  const children = new Map();
  for (const session of held) {
    if (!session.dispatcher) continue;
    if (hides(session)) continue;
    const parent = session.dispatcher.session;
    if (!children.has(parent)) children.set(parent, []);
    children.get(parent).push(session);
  }
  // A session stands at the top where nothing dispatched it, or where its dispatcher is not drawn:
  // an orphan follows its dispatcher's level, never vanishing with a hidden dispatcher.
  const shown = new Set(visible.map((session) => session.id));
  const tops = visible.filter((session) => !session.dispatcher || !shown.has(session.dispatcher.session));
  const order = sorted();
  if (order) {
    const s = order.descending ? -1 : 1;
    tops.sort((a, b) => s * (a[order.key] < b[order.key] ? -1 : a[order.key] > b[order.key] ? 1 : 0));
  }
  const drawn = [];
  for (const session of tops) {
    const kids = children.get(session.id) || [];
    drawn.push(row({ session, children: session.agents }));
    for (const kid of kids) drawn.push(row({ session: kid, dispatched: kid.dispatcher }));
  }
  if (!drawn.length) drawn.push(empty(held.length, found));
  document.getElementById('rows').replaceChildren(...drawn);
};

const show = (feed) => {
  held = feed.filter((entry) => entry.stores === undefined);
  found = feed.reduce((sum, entry) => sum + (entry.stores || 0), 0);
  // A harness box the feed holds no session for is disabled: left checked it would report filtering
  // a harness the feed has none of, and left pressable it would hide nothing on every press. A box it
  // disables is checked again, so the disabled box neither hides rows nor carries an "off" the reader
  // never chose; one the feed still holds keeps whatever state the reader left it in.
  for (const harness of HARNESSES) {
    const box = document.getElementById('harness-' + harness);
    box.disabled = !held.some((session) => session.harness === harness);
    if (box.disabled) box.checked = true;
  }
  sync();
  draw();
};

// The page's state, in the page's URL: each control whose state deviates from its own default — the
// child-rows box off, each harness box on — and the head the table sorts on with the order it stands
// in. A page standing at every control's default and sorted on nothing is the page it opened on, so
// its link carries no query at all — the short URL for an untouched page, and the reader's own
// choices for one they changed. The URL the page shows is the link they copy:
// opened again it reads the same state back (`restore`).
const sync = () => {
  const params = new URLSearchParams();
  for (const control of document.querySelectorAll('.controls input')) {
    if (control.name && control.checked !== control.defaultChecked) params.append(control.name, control.value);
  }
  for (const head of document.querySelectorAll('.sort')) {
    const cell = head.closest('th');
    const state = cell ? cell.getAttribute('aria-sort') : null;
    if (state === 'ascending' || state === 'descending') {
      params.append('sort', head.dataset.sort + (state === 'descending' ? '-descending' : ''));
    }
  }
  const query = params.toString();
  history.replaceState(null, '', location.pathname + (query ? '?' + query : ''));
};

// The state the page's URL carries, read back into the page before its feed arrives: a control the
// link names reads the opposite of its own default, and a head in the order the link names, the heads
// a link names none of left as the page carries them. The link names one head — the page stands
// sorted on one — so a URL carrying more takes the first and drops the rest, and no two heads are
// ever marked sorted by a link `sync()` did not write.
const restore = () => {
  const params = new URLSearchParams(location.search);
  for (const control of document.querySelectorAll('.controls input')) {
    if (control.name) control.checked = params.getAll(control.name).includes(control.value) ? !control.defaultChecked : control.defaultChecked;
  }
  const sort = params.get('sort');
  for (const head of document.querySelectorAll('.sort')) {
    const cell = head.closest('th');
    const state = sort === head.dataset.sort ? 'ascending' : sort === head.dataset.sort + '-descending' ? 'descending' : 'none';
    if (cell) cell.setAttribute('aria-sort', state);
  }
};

// Column heads: a head's three-press cycle — its first press sorts ascending, its second descending,
// its third returns the feed's own order and the table to no sorted head at all. A head's `data-sort`
// is the feed entry's own key its column sorts on. The sort state is the column head's own —
// `aria-sort` on the `<th>`, where a table's sort belongs, `none` standing for the unsorted table as
// headers attribute it — so the button is the label and the press, and the cell announces the order.
// The arrow marks the two orders a press sets; the third press leaves `none`, with no arrow, which is
// the same head the page opened on. A press writes the page's state to its URL, as a control's change
// does, and redraws the table.
for (const label of document.querySelectorAll('.sort')) {
  label.addEventListener('click', () => {
    const cell = label.closest('th');
    const key = label.dataset.sort;
    const order = sorted();
    const next = !order || order.key !== key ? { key, descending: false } : order.descending ? null : { key, descending: true };
    for (const other of document.querySelectorAll('.sort')) other.closest('th').setAttribute('aria-sort', 'none');
    if (next && cell) cell.setAttribute('aria-sort', next.descending ? 'descending' : 'ascending');
    sync();
    draw();
  });
}
for (const control of document.querySelectorAll('.controls input')) {
  control.addEventListener('change', () => {
    sync();
    draw();
  });
}
restore();

// The feed's failure names itself in the page, in the feed's own words, and is no session's absence:
// the no-records reading stands for a feed that answered with nothing to draw.
const notice = (error) => {
  const line = document.getElementById('notice');
  line.textContent = 'The traces feed could not be read: ' + String(error.message || error) + '.';
  line.hidden = false;
};

fetch(FEED, { cache: 'no-store' })
  .then((response) => {
    // A refused feed's body names the failure — the handler's `{"error": ...}` — and that text is the
    // notice's; a response carrying none speaks for its status alone.
    if (!response.ok) {
      return response.json().then(
        (answer) => { throw new Error(answer.error || 'HTTP ' + response.status); },
        () => { throw new Error('HTTP ' + response.status); },
      );
    }
    return response.json();
  })
  .then((feed) => {
    try {
      show(feed);
    } catch (error) {
      // The page's own defect, which is no feed's absence: it warns and leaves the rows as they stand
      // rather than reaching the catch below, whose notice speaks for a feed that could not be read.
      console.warn('the index could not draw the feed: ' + String(error));
    }
  })
  .catch((error) => {
    console.warn('the traces feed could not be read: ' + String(error));
    notice(error);
  });
})();
</script>
</body>
</html>
"""
