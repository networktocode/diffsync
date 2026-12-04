"""Generate the code reference page.

This file is owned by the cookiecutter template, so do not edit it in the project.
To leave modules out of the reference, list them in `mkdocs.yml`:

    extra:
      code_reference_exclude:
        - "diffsync.some_module"

A listed module is left out together with its submodules.
"""

from pathlib import Path

import mkdocs_gen_files

PACKAGE = "diffsync"
EXCLUDE = tuple(mkdocs_gen_files.config["extra"].get("code_reference_exclude", []))


def module_name(file_path):
    """Return the dotted module name for a Python file."""
    parts = file_path.with_suffix("").parts
    return ".".join(parts[:-1] if parts[-1] == "__init__" else parts)


def is_excluded(name):
    """Return whether a module is listed in `EXCLUDE` or sits under a listed module."""
    return any(name == excluded or name.startswith(f"{excluded}.") for excluded in EXCLUDE)


names = {module_name(file_path) for file_path in Path(PACKAGE).rglob("*.py") if file_path.name != "__main__.py"}
modules = sorted(name for name in names if not is_excluded(name))

# A wrong package path yields no files, which would otherwise publish an empty page.
if not modules:
    raise SystemExit(f"No modules found under `{PACKAGE}/` for the code reference.")

with mkdocs_gen_files.open("dev/code_reference.md", "w") as fd:
    print("# Code Reference\n", file=fd)
    for module in modules:
        print(f"::: {module}\n", file=fd)

# The page is generated, so "edit this page" should lead to this script.
mkdocs_gen_files.set_edit_path("dev/code_reference.md", "generate_code_reference_pages.py")
