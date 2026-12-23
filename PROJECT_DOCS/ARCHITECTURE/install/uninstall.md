# Uninstall

`devpro uninstall` is the uninstall's one entry, a verb of `cli.py`, and `devpro/install/uninstall.py`
holds it. `uninstall_target` refuses the target and `--subdir` with the install's own
`require_existing_target`, `require_outside_package_source` and `require_subdir_inside` before any
harness is resolved, the first two given the verb so their refusals name the uninstall. It then
resolves every supported harness's directories with `install_target.resolve_install_target` given
that harness, so the two verbs agree on every directory, and keeps each harness with an installed
tree; `--harness` narrows those to the one it names. A harness that `install_target.takes_install_at` refuses at the
target (Install entry) is not resolved, since it has no installed tree there and resolving it
would refuse, and the run goes on to the other harnesses' trees; with `--harness` naming it the run
reports `not installed: <target> — nothing removed`. A harness has an installed tree where its
install directory is a symlink, or holds every owner-less `harness_files` entry carrying its marker
(`install.holds_installed_plugin`, the test `_refuse_beside_user_level_plugin` makes of a user-level
plugin). Each such harness, in name order, runs `uninstall_for_harness`; a refusal is raised as
`harness '<name>': …` and stops the loop, as `install_selected`'s does.

Each harness's uninstall runs behind the install's preflight (`preflight.run_preflighted`; Renders and copies,
Preflight): it runs into a scratch copy of the paths it manages, and the comparison decides the
nothing-to-remove report, `--dry-run`'s listing and the real run, so the dry run cannot drift from
the uninstall. Its managed set is the install directory, managed whole as an install manages it
(`every_entry_below`), and the `paths` of the agents file's removal check.

Every check runs before the first removal: the install directory's symlink refusal
(`refuse_symlinked_install_directory`, given the verb, whose remedy is removing the link), the
running-copy refusal (`is_the_running_copy`, read on the real install directory) and the agents
file's removal check (`agents_file.checked_block_removal`). It then empties the install directory
with the replacement's own `replaced`, keeping the agents file's paths where they lie inside it
(mage), removes the directory where that leaves it empty, and writes the removal. The agents file it
reads is the one the install writes, in the directory the install's own `agents_file_directory`
decides: the harness directory where `_installs_agents_file` holds, the project root where
`_is_project_install_of_a_nested_plugin` holds. A project-root block is left where
another nested harness still has an installed tree at that project root once this harness's tree
is gone, judged before the removal is planned, so the block goes with the last tree that keeps it.
