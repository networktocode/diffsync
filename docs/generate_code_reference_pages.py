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

modules = set()
for file_path in Path(PACKAGE).rglob("*.py"):
    parts = list(file_path.with_suffix("").parts)
    if parts[-1] == "__main__":
        continue
    if parts[-1] == "__init__":
        parts = parts[:-1]
    module = ".".join(parts)
    if any(module == excluded or module.startswith(f"{excluded}.") for excluded in EXCLUDE):
        continue
    modules.add(module)

# A wrong package path yields no files, which would otherwise publish an empty page.
if not modules:
    raise SystemExit(f"No modules found under `{PACKAGE}/` for the code reference.")

with mkdocs_gen_files.open("dev/code_reference.md", "w") as fd:
    print("# Code Reference\n", file=fd)
    for module in sorted(modules):
        print(f"::: {module}\n", file=fd)

# The page is generated, so "edit this page" should lead to this script.
mkdocs_gen_files.set_edit_path("dev/code_reference.md", "generate_code_reference_pages.py")
