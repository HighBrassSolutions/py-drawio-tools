# py-drawio-tools

[![Tests](https://github.com/HighBrassSolutions/py-drawio-tools/actions/workflows/tests.yml/badge.svg?branch=master)](https://github.com/HighBrassSolutions/py-drawio-tools/actions/workflows/tests.yml?query=branch%3Amaster)
[![Coverage](https://img.shields.io/badge/coverage-100%25-brightgreen)](https://github.com/HighBrassSolutions/py-drawio-tools/actions/workflows/tests.yml?query=branch%3Amaster)
[![PyPI](https://img.shields.io/pypi/v/py-drawio-tools)](https://pypi.org/project/py-drawio-tools/)
[![Python versions](https://img.shields.io/pypi/pyversions/py-drawio-tools)](https://pypi.org/project/py-drawio-tools/)

Create, edit and export draw.io diagrams in Python, including exporting only the part of a page enclosed by a marker shape.

py-drawio-tools reads and writes `.drawio` files as a tree of Python objects (documents, pages, layers and cells), so
diagrams can be generated from code, edited programmatically and exported to images as part of a build.

Its main feature is **exporting only part of a page**: mark a region with a shape and export just the cells that lie
inside it. This lets you keep one large diagram as the single source of truth and still produce separate images for
each section of a document, without maintaining a copy of the diagram per image.

## Features

- Load, modify and save `.drawio` files, including shapes, arrows, layers and multiple pages
- Create new diagrams from scratch
- Export pages to PNG using the draw.io desktop app
- Export only the cells enclosed by a given shape, optionally using dedicated (invisible) marker layers
- Skip exports whose source diagram hasn't changed, using an optional cache

## Installation

py-drawio-tools requires Python 3.10 or newer and is published on [PyPI](https://pypi.org/project/py-drawio-tools/)
(imported as `py_drawio_tools`):

```shell
pip install py-drawio-tools
```

To get the latest unreleased version, install it from GitHub instead:

```shell
pip install git+https://github.com/HighBrassSolutions/py-drawio-tools.git
```

### Installing draw.io

Exporting images additionally requires the [draw.io desktop app](https://github.com/jgraph/drawio-desktop/releases).
Reading, editing and saving diagrams works without it.

| Platform | Command                                                      |
|----------|--------------------------------------------------------------|
| macOS    | `brew install --cask drawio`                                 |
| Windows  | `winget install --id JGraph.Draw --exact`                    |
| Windows  | `choco install drawio`                                       |
| Linux    | `sudo snap install drawio`                                   |
| Linux    | `flatpak install flathub com.jgraph.drawio.desktop`          |

Installers (`.dmg`, `.exe`, `.deb`, `.rpm`, AppImage) are also available on the
[releases page](https://github.com/jgraph/drawio-desktop/releases).

By default, the exporter expects draw.io to be in PATH (`drawio`). If it isn't, pass the path to the executable:

```python
from pathlib import Path

from py_drawio_tools.exporter import DrawIoExporter

exporter = DrawIoExporter(draw_io=Path("/snap/bin/drawio"))
```

Typical locations:

| Installed via         | Executable                                                     |
|-----------------------|----------------------------------------------------------------|
| Windows installer     | `C:\Program Files\draw.io\draw.io.exe`                         |
| `.deb` / `.rpm`       | `/usr/bin/drawio`                                              |
| Snap                  | `/snap/bin/drawio`                                             |
| Flatpak (system-wide) | `/var/lib/flatpak/exports/bin/com.jgraph.drawio.desktop`       |

draw.io is an Electron app and needs a display, even when exporting from the command line. On headless Linux
machines (e.g. CI runners), install `xvfb` and point `draw_io` to a small wrapper script that runs draw.io in a
virtual display:

```shell
#!/bin/sh
exec xvfb-run --auto-servernum /usr/bin/drawio "$@"
```

## Example

Export the area of a diagram that is enclosed by the shape with the ID `frame_backend`:

```python
from pathlib import Path

from py_drawio_tools.exporter import DrawIoExporter

exporter = DrawIoExporter(marker_layers=["Markers"])
exporter.export(Path("architecture.drawio"), page="Overview", out_path=Path("images/backend.png"),
                limit_export="frame_backend")
```

The documentation explains how to create and edit diagrams, how partial exports decide which cells to keep, and
how the library is structured.

## Documentation

The documentation is published at https://highbrasssolutions.github.io/py-drawio-tools/ and redeployed on every push
to `master`.

The documentation is built with [MkDocs](https://www.mkdocs.org/). It contains a usage guide, an architecture
overview generated from the code, and an API reference generated from the docstrings:

```shell
uv sync
uv run mkdocs build --strict   # output in artifacts/docs/
uv run mkdocs serve            # live preview on http://127.0.0.1:8000
```

## Development

The project uses [uv](https://docs.astral.sh/uv/). `uv sync` installs the package with all dependency groups (tests
and docs). The checks below are the ones run in CI:

```shell
uv sync
uv run pytest --cov=py_drawio_tools --cov-branch --cov-fail-under=100
uv run mypy .
uv run ruff check .
uv run mkdocs build --strict
```

The export tests call the draw.io desktop app, so it needs to be installed to run the full test suite.

### Releasing

Every merge to `master` is published to PyPI if the version in `pyproject.toml` isn't on PyPI yet. To release, bump
the version in the pull request:

```shell
uv version --bump patch   # or minor / major
```

After the merge, the publish workflow waits for approval of the `pypi` environment, uploads the package, then tags
the commit as `vX.Y.Z` and creates a GitHub release. Merges without a version bump don't publish anything.

## License

py-drawio-tools is released under the [MIT License](https://github.com/HighBrassSolutions/py-drawio-tools/blob/master/LICENSE).
