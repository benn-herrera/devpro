"""`devpro <verb>` (or `python3 -m devpro <verb>`): the argparse surface and dispatch."""

import argparse
import logging
import os
import sys
from pathlib import Path

from devpro import __version__, log
from devpro.components import COMPONENTS, NAME, Components, selection
from devpro.context import (
    DEFAULT_FAMILY,
    DEFAULT_HARNESS,
    HarnessSettings,
    Render,
    build_render,
    families,
    harness_named,
    map_spec,
    pins_spec,
    read_settings,
)
from devpro.doccheck.cli import VERBS as CHECK_VERBS
from devpro.errors import InputError
from devpro.vocabulary import HarnessText, key

_logger = logging.getLogger(__name__)

_DRY_RUN_HELP = "print what the install would create, change and remove; write nothing"

DICING_VERBS = (
    "dice",
    "undice",
    "check-links",
    "check-tree",
)
"""The dicing verbs, added by `devpro.dicing.cli.add_verbs` and dispatched to its `run`."""

PROFILER_VERB = "profiler"
"""The profiler verb, added by `devpro.profiler.cli.add_verbs` and dispatched to its `run`."""

DASHBOARD_VERB = "dashboard"
"""The dashboard verb, added by `devpro.dashboard.cli.add_verbs` and dispatched to its `run`."""


def _add_tuning_flags(verb: argparse.ArgumentParser, *, harness_default: str | None, harness_help: str) -> None:
    verb.add_argument("--harness", default=harness_default, metavar="NAME", help=harness_help)
    verb.add_argument(
        "--family",
        default=DEFAULT_FAMILY,
        metavar="NAME",
        help=f"the model family to tune for: one of {', '.join(families())}; default %(default)s",
    )
    verb.add_argument(
        "--config-file",
        metavar="FILE",
        default=None,
        help=(
            "[<harness>] settings, install among them, and [<harness>.model-map] entries; read in place of "
            "~/.config/devpro/devpro.toml"
        ),
    )


def _add_components(verb: argparse.ArgumentParser) -> None:
    verb.add_argument(
        "--components",
        metavar="CSV",
        default=None,
        help=f"the optional components to turn on, comma-separated: {', '.join(COMPONENTS)}; default none",
    )


def _add_maintainer_verbs(verbs: "argparse._SubParsersAction[argparse.ArgumentParser]") -> None:
    """`dev-render --out DIR` with the tuning flags, `render-agents-file HARNESS OUT` and
    `harness NAME KEY`: the repository's own scripts' verbs."""
    render = verbs.add_parser("dev-render", help="render the definitions into DIR", allow_abbrev=False)
    _add_components(render)
    render.add_argument("--out", required=True, type=Path, metavar="DIR", help="an existing output root")
    _add_tuning_flags(render, harness_default=DEFAULT_HARNESS, harness_help="the harness to render for")
    fresh = verbs.add_parser("render-agents-file", help="write a fresh agents file to OUT", allow_abbrev=False)
    _add_components(fresh)
    fresh.add_argument("harness", metavar="HARNESS")
    fresh.add_argument("out", type=Path, metavar="OUT")
    query = verbs.add_parser("harness", help="print a harness's KEY value", allow_abbrev=False)
    query.add_argument("name", metavar="NAME")
    query.add_argument("key", choices=[key(part) for part in HarnessText], metavar="KEY")


def build_parser() -> argparse.ArgumentParser:
    """One verb, required: `install TARGET [--subdir DIR] [--verbose] [--dry-run]` with the tuning flags;
    `install-agents-file DIR [--harness NAME] [--dry-run]`; the four dicing verbs
    `devpro.dicing.cli.add_verbs` adds, the four check and plan-ticket verbs
    `devpro.doccheck.cli.add_verbs` adds, the `profiler` verb `devpro.profiler.cli.add_verbs` adds, the
    `dashboard` verb `devpro.dashboard.cli.add_verbs` adds; and, only where the environment's `DEVPRO_DEV`
    is `1`, the maintainer verbs `dev-render`, `render-agents-file` and `harness`. Elsewhere argparse
    refuses those as it does any verb the command lacks.
    `install`, `dev-render` and `render-agents-file` take `[--components=CSV]`, turning no optional
    component on by default. The top-level `--version` prints the bare version. allow_abbrev=False on
    every parser.
    """
    from devpro.dashboard.cli import add_verbs as add_dashboard_verbs
    from devpro.dicing.cli import add_verbs
    from devpro.doccheck.cli import add_verbs as add_check_verbs
    from devpro.profiler.cli import add_verbs as add_profiler_verbs

    parser = argparse.ArgumentParser(prog="devpro", allow_abbrev=False)
    parser.add_argument("--version", action="version", version=__version__)
    verbs = parser.add_subparsers(dest="verb", required=True)
    installing = verbs.add_parser(
        "install", help="render the set into its install directory and copy its packages", allow_abbrev=False
    )
    _add_components(installing)
    installing.add_argument("target", type=Path, metavar="TARGET", help="an existing project or harness directory")
    installing.add_argument(
        "--subdir",
        metavar="DIR",
        default=None,
        help="the harness directory is TARGET/DIR, TARGET being the project root, DIR inside it; empty makes it TARGET itself",
    )
    installing.add_argument("--verbose", "-v", action="store_true", help="report every file written")
    installing.add_argument("--dry-run", action="store_true", help=_DRY_RUN_HELP)
    _add_tuning_flags(
        installing,
        harness_default=None,
        harness_help=(
            "the harness to install for; without it, every harness the devpro settings file names, else "
            "detected from TARGET"
        ),
    )
    agents_file = verbs.add_parser("install-agents-file", help="install the agents file block", allow_abbrev=False)
    agents_file.add_argument("directory", type=Path, metavar="DIR")
    agents_file.add_argument(
        "--harness",
        metavar="NAME",
        default=None,
        help="inferred, when absent or empty, from DIR being a harness's user directory",
    )
    agents_file.add_argument(
        "--dry-run", action="store_true", help="print which files the install would create or change; write nothing"
    )
    add_verbs(verbs)
    add_check_verbs(verbs)
    add_profiler_verbs(verbs)
    add_dashboard_verbs(verbs)
    if os.environ.get("DEVPRO_DEV") == "1":
        _add_maintainer_verbs(verbs)
    return parser


def _tuned(args: argparse.Namespace, *, harness: str, entry: HarnessSettings | None, components: str) -> Render:
    """The render for `harness`, tuned by `entry`'s map and pins where the settings file names it."""
    ctx = build_render(
        harness=harness,
        components=components,
        family=args.family,
        supply=None if entry is None else entry.supply,
        pins=None if entry is None else entry.pins,
    )
    primary, step_down = pins_spec(ctx.agent_pins)
    _logger.info(
        "tuning: family=%s category[%s] pins[%s] step-down-pins[%s] harness=%s",
        ctx.family.name,
        map_spec(ctx.category_map),
        primary,
        step_down,
        ctx.harness.name,
    )
    return ctx


def _settings_entry(settings: dict[str, HarnessSettings] | None, harness: str) -> HarnessSettings | None:
    """The devpro settings file's entry for `harness`, where there is a file and it names that harness."""
    return None if settings is None else settings.get(harness)


def _run(args: argparse.Namespace, *, parser: argparse.ArgumentParser) -> None:
    if args.verb == "dev-render":
        from devpro.render import render_all, write_renders

        settings, _ = read_settings(args.config_file)
        components = args.components or ""
        renders = render_all(
            _tuned(args, harness=args.harness, entry=_settings_entry(settings, args.harness), components=components)
        )
        for path in write_renders(args.out, renders):
            _logger.info("wrote %s", path)
    elif args.verb == "install":
        from devpro.install.install import install_for_harness, install_selected, uncommitted_sources

        settings, settings_path = read_settings(args.config_file)

        def tuned(harness: str, entry: HarnessSettings | None, components: str) -> Render:
            return _tuned(args, harness=harness, entry=entry, components=components)

        if args.harness is not None or settings is None:
            install_for_harness(
                args.target,
                harness=args.harness,
                entry=None if args.harness is None else _settings_entry(settings, args.harness),
                tuned=tuned,
                components=args.components,
                subdir=args.subdir,
                verbose=args.verbose,
                dry_run=args.dry_run,
                uncommitted=uncommitted_sources,
            )
        else:
            install_selected(
                args.target,
                settings,
                path=settings_path,
                tuned=tuned,
                components=args.components,
                subdir=args.subdir,
                verbose=args.verbose,
                dry_run=args.dry_run,
                uncommitted=uncommitted_sources,
            )
    elif args.verb == "install-agents-file":
        from devpro.install.agents_file import preflighted_agents_file_install
        from devpro.install.install import uncommitted_sources
        from devpro.install.install_target import agents_file_harness

        harness = harness_named(agents_file_harness(args.directory, args.harness))
        preflighted_agents_file_install(
            args.directory, harness, Components(), uncommitted=uncommitted_sources, dry_run=args.dry_run
        )
    elif args.verb == "render-agents-file":
        from devpro.render import render_agents_file, scope_name

        harness = harness_named(args.harness)
        text = render_agents_file(harness, selection(args.components or ""), scope=scope_name(harness, args.out.parent))
        args.out.write_text(text, encoding="utf-8")
        _logger.info("wrote %s", args.out)
    elif args.verb == DASHBOARD_VERB:
        from devpro.dashboard.cli import run as run_dashboard

        sys.exit(run_dashboard(args))
    elif args.verb in DICING_VERBS:
        from devpro.dicing.cli import run as run_dicing

        sys.exit(run_dicing(args, parser=parser))
    elif args.verb in CHECK_VERBS:
        from devpro.doccheck.cli import run as run_checks

        sys.exit(run_checks(args, parser=parser))
    elif args.verb == PROFILER_VERB:
        from devpro.profiler.cli import run as run_profiler

        sys.exit(run_profiler(args))
    else:
        bound = harness_named(args.name).bound(NAME)
        # One record per line; split on "\n" rather than splitlines() so an empty value still prints its line.
        for line in bound.text(HarnessText("_".join(args.key.split("-")))).split("\n"):
            _logger.info("%s", line)


def main(argv: list[str] | None = None) -> None:
    """Run the verb. An InputError or OSError logs `error: <msg>` at ERROR and exits 2. Any other
    exception escaping the verb, bar SystemExit and KeyboardInterrupt, logs `fatal: <failure>` with its
    traceback at CRITICAL and exits 1."""
    log.configure()
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        _run(args, parser=parser)
    except (InputError, OSError) as exc:
        _logger.error("error: %s", exc)
        sys.exit(2)
    except Exception as exc:
        _logger.critical("fatal: %s: %s", type(exc).__name__, exc, exc_info=exc)
        sys.exit(1)
