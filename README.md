# Dapy Template Project

A ready-to-use template for developing distributed algorithms with **dapy** and visualizing traces with **dapyview**.

This folder is intended to become the public GitHub template repository:
https://github.com/xdefago/dapy-template

## Prerequisites

- **Python 3.13+**
- **git** installed (required because dependencies are installed from GitHub)
- One of: **uv** (recommended), **pip**, or **poetry**

> If you do not have git installed on macOS, install Xcode Command Line Tools.

## Quick Start (using the template on GitHub)

1. Go to https://github.com/xdefago/dapy-template
2. Click **Use this template** to create your own repository.
3. Clone your new repo and install dependencies:

### Using uv (recommended)
```bash
uv sync
```

### Using pip
```bash
pip install -r requirements.txt
```

### Using poetry
```bash
poetry install
```

## Verify Installation

```bash
python -c "import dapy; print(dapy.__version__)"
```

## Project Structure

```
.
├── README.md
├── pyproject.toml
├── requirements.txt
├── requirements-json.txt
├── src/
│   ├── broadcast/             # Working example: flooding broadcast
│   │   ├── __init__.py
│   │   ├── run_bcast.py
│   │   └── algo/
│   │       ├── __init__.py
│   │       └── algorithm.py
│   └── my_algo/               # Your algorithm template
│       ├── __init__.py
│       ├── algorithm.py
│       └── run_my_algo.py
├── tests/
│   └── test_broadcast.py
└── traces/                    # Trace outputs
```

## Run the Example (Broadcast)

```bash
uv run run-bcast
```

This creates a trace file in traces/ and prints basic statistics.

### Visualize with dapyview

```bash
dapyview traces/broadcast_trace.pkl
```

## Start Your Own Algorithm

1. Edit src/my_algo/algorithm.py
2. Uncomment and wire your algorithm in src/my_algo/run_my_algo.py
3. Run it:

```bash
uv run run-my-algo
```

## Dependency Notes (GitHub sources)

All dependencies use GitHub URLs (e.g., dapy[ui] @ git+https://github.com/xdefago/dapy.git).
Make sure:
- You have git installed
- Your network allows GitHub access (https)

If you cannot use GitHub dependencies, you can later replace them with a PyPI release when available.

## Tests

```bash
uv run pytest
```

## Links

- dapy: https://github.com/xdefago/dapy
- dapyview guide: https://xdefago.github.io/dapy/dapyview-guide.html
- API docs: https://xdefago.github.io/dapy/api

## License

Use any license you prefer for your own repository.
