"""The shared installed trees `_prior_install` copies from"""

from collections.abc import Mapping
from pathlib import Path

from .conftest import _files


def test_no_installed_file_holds_its_install_directory_s_absolute_path(
    _installed_projects: Mapping[tuple[str, ...], Path],
) -> None:
    """Every tree `_installed_projects` builds is free of its own absolute path, so `_prior_install`'s
    copy, which keeps only the basename, is that install's tree. Defect (TEST_PRECONDITION): an
    installed file holding the absolute install path, which a copied tree would carry wrongly."""
    holding = [
        f"{project}/{name}"
        for project in _installed_projects.values()
        for name, content in _files(project).items()
        if str(project).encode() in content
    ]
    assert holding == []
