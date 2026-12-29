# Scaffold

A tiny, zero-dependency Python CLI that generates a starter front-end folder (`index.html`, `style.css`, `script.js`) in your current working directory.

## Features

- Creates a folder (default: `front-end`) with three boilerplate files in one command
- Accepts a custom folder name as a command-line argument
- Installable as a global `scaffold` CLI command via `pyproject.toml`
- Python standard library only - no runtime dependencies

## Requirements

- Python 3.12+ (see `.python-version`)
- [uv](https://docs.astral.sh/uv/) recommended for installing and developing

## Installation

Install as a CLI tool from the repository root:

```sh
uv tool install .
```

Or with pip:

```sh
pip install .
```

For local development (editable install):

```sh
uv venv
uv pip install -e .
```

## Usage

```sh
scaffold                 # creates ./front-end/
scaffold my-project      # creates ./my-project/
```

From a source checkout without installing:

```sh
python main.py
python main.py my-project
```

Generated files:

| File | Contents |
| --- | --- |
| `index.html` | Minimal HTML5 document linking `style.css` and `script.js` (as a module) |
| `style.css` | Basic `box-sizing`, margin, and padding reset |
| `script.js` | `console.log("Hello World!")` |

`os.makedirs(..., exist_ok=True)` allows nested folder paths. Files are opened in `"w"` mode, so existing `index.html`, `style.css`, or `script.js` in the target folder will be overwritten.

## Project Structure

```
.
├── main.py          # CLI entry point and boilerplate templates
├── pyproject.toml   # Package metadata and `scaffold` console script
├── uv.lock          # uv lockfile (virtual root package only)
├── .python-version  # Pinned Python version (3.12)
├── LICENSE          # MIT License
└── README.md
```

## Development Process

The project was built incrementally, one concern per commit:

1. **Initial setup** (`ca8b65e`) — Added `pyproject.toml`, `.gitignore`, `.python-version`, `uv.lock`, an empty `README.md`, and a minimal `main.py`.
2. **Confirm working directory** (`e9e177c`, `b4d9fa4`) — Printed `os.getcwd()`, then stored it in the `DIRECTORY` constant.
3. **Scaffold boilerplates** (`6360700`) — Added the `Boilerplate` dictionary (HTML, CSS, JS) and wrote `index.html`, `style.css`, and `script.js` into `DIRECTORY`.
4. **Custom folder name** (`7d717b8`) — Read `sys.argv[1]` for the target folder (defaulting to `front-end`), created it with `os.makedirs`, and wrote the files inside it.
5. **Package as a global CLI** (`5600092`) — Set the description and added `[project.scripts]` with `scaffold = "main:main"`.
6. **Fix script resolution and argument check** (`505842a`) — Added the setuptools `[build-system]`, corrected the console script target from `scaffold:main` to `main:main`, and replaced `sys.argv[1]` access with `len(sys.argv) <= 1` so running `scaffold` with no arguments doesn't crash.

### Working on the project

```sh
uv venv
uv pip install -e .
scaffold test-folder     # smoke-test the installed console script
```

With an editable install, edits to `main.py` take effect immediately. Run `uv build` to produce distribution artifacts in `dist/` (ignored by git).

## Contributing

Small, single-purpose commits with clear messages are welcome. Open an issue or PR describing what changed and how you tested `scaffold`.

## License

MIT — see [LICENSE](LICENSE).
