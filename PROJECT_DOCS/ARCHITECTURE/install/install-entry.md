# Install entry

`devpro install` is the install's one entry, and `python3 -m devpro install` the same verb
(Packaging); no recipe of this repository's runner file stands in front of it. The verb takes
TARGET, its one positional
argument, and `--components=CSV`, the optional components the invocation turns on, default none
(`cli._add_components`); a second positional is an argument argparse does not
recognize, refused with exit 2 before anything is written.
`devpro/install/install_target.py` resolves the target, writing nothing: `resolve_install_target`
normalizes the target lexically — made absolute, `..` collapsed — detects the harness from values
no component changes (`_detected_harness`), binds that harness to the plugin, and returns the harness,
the harness directory (`InstallTarget.harness_dir`) and the project root (`InstallTarget.project_root`),
each built from that lexical path.

The devpro settings file, where it exists, selects the harnesses `install` drives — the
naming rule and the settings' semantics are SPEC.md, Install destination. `install_target.py`
provides the per-harness directory judgment the `detect` setting needs;
`_detected_harness`'s single-harness resolution stays the no-config path's. Without the file, or
with `--harness` given, the resolution is the one above. One read of the file serves the
selection and every harness's render. `install` uses the project root as spelled. The install directory's path relative to it
(`_harness_relpath`) is taken as both are spelled. The harness and harness directory follow
SPEC.md, Install destination; every directory name is read from the `Harness` values
(`project_harness_dir`, `user_harness_dir`, and `plugin_parent_dir` for a harness-directory plugin,
`Harness.is_harness_dir_plugin`: a harness whose harness directory is itself a plugin), and the
home-directory and user-harness-directory comparisons resolve both sides, so two spellings of one
directory compare equal. The resolver decides neither the install directory nor whether the
install is user-level. Both routes into the install call one per-harness step,
`install.install_for_harness`: `install_selected`'s loop over the harnesses the settings file names,
and `cli.py`'s single-harness path, the resolution above. The render builder is the caller's, since
the render is tuned from the command's own arguments. The step resolves the target, chooses the
component list, has the builder build the render and runs `preflighted_install`. `install_selected`
alone names the harness in a refusal, as `harness '<name>':`, and hands every harness installing
into one project root the same store rename, so a run renames a project's stores once. The step
passes the harness directory to `preflighted_install`, whose scratch run hands `install` the scratch
copy to write and the real harness directory as `real_harness_dir`. `install` computes
`root = harness_dir / harness.plugin_dir` from the directory it writes and decides user-level from
`install_target.is_user_dir(harness, real_dir)`, `real_dir` being the real harness directory,
whatever the route to it, and then renders
and skips the packages, guardrail and the runner include lines, and the harness resources but the
entry that registers the plugin and the guardrail resource beside it (Install, Renders and copies). The wholesale replacement is in terms of
the install directory, and the agents file in terms of the harness directory, which holds the
install directory. `install.py` writes the agents file in the harness directory on a user-level
install and for a harness-directory plugin whose harness directory is not the project root. A
project install of a nested plugin writes it in the project root (Agents File). `resolve_install_target` makes the
target, harness and `--subdir` refusals of SPEC.md, Install destination, before anything is written;
the `--subdir` refusal is judged as typed. It adds the unexpanded-`~` hint to the target refusal
where the target's first component is `~`. Whether a harness takes an install at a target is one predicate,
`install_target.takes_install_at`: false, for a harness whose `user_level` is false (a0lite), at a
target that is the home directory and at one whose harness directory, as `resolve_install_target`
resolves it, is the harness's `instance_home` or lies inside it, the two compared resolved.
`resolve_install_target` refuses where it is false, naming the harness. The settings-file loop
(`install.install_selected`), the uninstall's search for installed trees and detection in the home
directory read it and pass over the harness there instead, so a home directory holding
`~/.a0lite/config/.a0lite` selects no harness for a0lite, under detection and the `detect` setting
alike, and no other site tests `user_level` for this. Refused too, with nothing written: an install directory that is a symlink — the wholesale
replacement would clear and write through it into whatever it names. The refusal is not one of
these: it is decided inside `install`, beside the devpro-copy symlink refusal and after `root` is
computed, still before the first write (Renders and copies). `check_runner` refuses a runner file that
cannot be read or decoded. Every such check, the agents file's included, runs before the first
write, and the install directory itself is created after them; the replacement runs after them
and before the first write. A write that then fails at the
operating system is reported by `cli.main` as `error:` with exit 2.

