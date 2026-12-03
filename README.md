# Diffsync

<!--
Developer Note - Remove Me!

The README will have certain links/images broken until the PR is merged into `develop`. Update the GitHub links with whichever branch you're using (main etc.) if different.

The logo of the project is a placeholder (docs/images/icon-diffsync.png) - please replace it with your app icon, making sure it's at least 200x200px and has a transparent background!

To avoid extra work and temporary links, make sure that publishing docs (or merging a PR) is done at the same time as setting up the docs site on RTD, then test everything.
-->

<p align="center">
  <img src="https://raw.githubusercontent.com/networktocode/diffsync/develop/docs/images/icon-diffsync.png" class="logo" height="200px">
  <br>
  <a href="https://github.com/networktocode/diffsync/actions"><img src="https://github.com/networktocode/diffsync/actions/workflows/ci.yml/badge.svg?branch=main"></a>
  <a href="https://diffsync.readthedocs.io/en/latest/"><img src="https://readthedocs.org/projects/diffsync/badge/"></a>
  <a href="https://pypi.org/project/diffsync/"><img src="https://img.shields.io/pypi/v/diffsync"></a>
  <a href="https://pypi.org/project/diffsync/"><img src="https://img.shields.io/pypi/dm/diffsync"></a>
  <br>
</p>

## Overview

> Developer Note: Add a long (2-3 paragraphs) description of what the library does, what problems it solves, etc.

## Documentation

Full documentation for this library can be found over on the [Diffsync Docs](https://diffsync.readthedocs.io/en/latest/) website:

- [User Guide](https://diffsync.readthedocs.io/en/latest/user/lib_overview/) - Overview, Using the Library, Getting Started.
- [Administrator Guide](https://diffsync.readthedocs.io/en/latest/admin/install/) - How to Install, Configure, Upgrade, or Uninstall the Library.
- [Developer Guide](https://diffsync.readthedocs.io/en/latest/dev/contributing/) - Extending the Library, Code Reference, Contribution Guide.
- [Release Notes / Changelog](https://diffsync.readthedocs.io/en/latest/admin/release_notes/).
- [Frequently Asked Questions](https://diffsync.readthedocs.io/en/latest/user/faq/).

### Contributing to the Documentation

You can find all the Markdown source for the App documentation under the [`docs`](https://github.com/networktocode/diffsync/tree/develop/docs) folder in this repository. For simple edits, a Markdown capable editor is sufficient: clone the repository and edit away.

If you need to view the fully-generated documentation site, you can build it with [MkDocs](https://www.mkdocs.org/). A container hosting the documentation can be started using the `invoke` commands (details in the [Development Environment Guide](https://diffsync.readthedocs.io/en/latest/dev/dev_environment/#docker-development-environment)) on [http://localhost:8001](http://localhost:8001). Using this container, as your changes to the documentation are saved, they will be automatically rebuilt and any pages currently being viewed will be reloaded in your browser.

Any PRs with fixes or improvements are very welcome!

## Questions

For any questions or comments, please check the [FAQ](https://diffsync.readthedocs.io/en/latest/user/faq/) first. Feel free to also swing by the [Network to Code Slack](https://networktocode.slack.com/) (channel `#networktocode`), sign up [here](http://slack.networktocode.com/) if you don't have an account.
