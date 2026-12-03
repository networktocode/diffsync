"""Generate the code reference page."""

from pathlib import Path

import mkdocs_gen_files

<<<<<<< HEAD
<<<<<<< HEAD
# Base path to the diffsync package
# When mkdocs runs this script, it runs from the project root
# So we need to reference the diffsync package relative to the project root
base_path = Path("diffsync")

# Directories to exclude from code reference generation
exclude_dirs = {"__pycache__", "static", "tests", "examples", "docs"}

for file_path in base_path.rglob("*.py"):
    # Skip files in excluded directories
    if any(part in exclude_dirs for part in file_path.parts):
        continue

    # Ensure the file is actually within the base_path directory
    try:
        file_path.relative_to(base_path)
    except ValueError:
        continue

    module_path = file_path.with_suffix("")
    doc_path = file_path.with_suffix(".md")
    full_doc_path = Path("code-reference", doc_path)
=======
PACKAGE = "diffsync"
>>>>>>> b52ddc9 (Cookie updated targeting develop by NetworkToCode Cookie Drift Manager Tool)
=======
PACKAGE = "diffsync"
>>>>>>> 5ce09ef (Cookie updated targeting develop by NetworkToCode Cookie Drift Manager Tool)

modules = set()
for file_path in Path(PACKAGE).rglob("*.py"):
    parts = list(file_path.with_suffix("").parts)
    if parts[-1] == "__main__":
        continue
    if parts[-1] == "__init__":
        parts = parts[:-1]
    modules.add(".".join(parts))

<<<<<<< HEAD
<<<<<<< HEAD
    with mkdocs_gen_files.open(full_doc_path, "w") as fd:
        IDENTIFIER = ".".join(parts)  # pylint: disable=invalid-name
        print(f"::: {IDENTIFIER}", file=fd)
=======
=======
>>>>>>> 5ce09ef (Cookie updated targeting develop by NetworkToCode Cookie Drift Manager Tool)
with mkdocs_gen_files.open("dev/code_reference.md", "w") as fd:
    print("# Code Reference\n", file=fd)
    for module in sorted(modules):
        print(f"::: {module}\n", file=fd)
<<<<<<< HEAD
>>>>>>> b52ddc9 (Cookie updated targeting develop by NetworkToCode Cookie Drift Manager Tool)
=======
>>>>>>> 5ce09ef (Cookie updated targeting develop by NetworkToCode Cookie Drift Manager Tool)

# The page is generated, so "edit this page" should lead to this script.
mkdocs_gen_files.set_edit_path("dev/code_reference.md", "generate_code_reference_pages.py")
