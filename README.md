# Scientific Python library

A reference pack provided by the pytemplate-hub maintainer. Adapted from
[scientific-python/cookie](https://github.com/scientific-python/cookie) (BSD-3-Clause); not affiliated
with or endorsed by its authors.

A typed, src-layout Python library for numerical code, following the layout and habits of the
Scientific Python Development Guide but run with uv instead of nox. It ships one NumPy function as a
worked example, numpydoc docstrings that double as doctests, Hypothesis property tests, and MkDocs
Material documentation that must build with `--strict`.

## Differences from the original

- Tooling runs on `uv` only: `uv sync`, `uv run pytest`, and so on. No nox, pre-commit, tox, or
  Makefile.
- Packaging uses hatchling with a static `version = "0.1.0"`. The original derives the version from
  git tags with hatch-vcs; this pack does not, so a generated project builds without a git
  repository.
- One build backend, one documentation engine (MkDocs Material with mkdocstrings), and one CI
  workflow for GitHub Actions. The original offers ten backends, three documentation engines,
  GitLab CI, compiled (pybind11, scikit-build, meson, maturin) layouts, and a repository checker.
- Checks run in the lifecycle: ruff (check and format), strict mypy, pytest (with doctests and
  Hypothesis), and `mkdocs build --strict`. The original's checks are not part of this pack.
- The example is a small NumPy moving average with a validated window, not a template of the
  original's `example.py`.
- Optional `numba` component: a numba-compiled version of the same function. numba publishes
  binary wheels for Python 3.11 through 3.15 (checked against its index for macOS arm64 and
  manylinux x86_64), so the component is offered.
- Python versions are 3.11 through 3.15, the range this pack's dependencies install on. The
  generated checks run only under the Python that `uv` selects on the machine that runs them.

## Profiles

| Profile | Kind | Status | What it adds |
| --- | --- | --- | --- |
| `library` | library | stable | src layout, a NumPy `moving_average`, numpydoc docstrings, doctests, Hypothesis property tests, MkDocs Material docs, a static CI workflow for Python 3.11 and 3.13. |

## Components

| Component | Optional | What it adds |
| --- | --- | --- |
| `numba` | yes | `accelerated.py` with `moving_average_jit`, a numba-compiled loop, its tests, and a docs page. Adds `numba>=0.68` to the dependencies. |

## Create a project

```bash
uvx pytemplate-uv@latest create my-lib -p library --template gh:yuxuzi/scientific-library --template-ref v1.0.0 -y
```

Add `-c numba` to include the optional component.

## What you get

```text
my-lib/
  pyproject.toml          # hatchling, static version, ruff, strict mypy, pytest, dependency groups
  README.md  AGENTS.md  CLAUDE.md  CHANGELOG.md  mkdocs.yml  .gitignore
  .github/workflows/ci.yml
  src/my_lib/
    __init__.py           # public API (__all__)
    smoothing.py          # moving_average, numpydoc docstrings with doctests
    accelerated.py        # numba component only
    py.typed
  tests/
    test_smoothing.py     # known answers and errors
    test_properties.py    # Hypothesis properties
    test_accelerated.py   # numba component only
  docs/
    index.md  api.md  accelerated.md   # accelerated.md is numba component only
```

## What the generated checks run

Each project's lifecycle runs, in order: `uv sync`, `uv run ruff check .`,
`uv run ruff format --check .`, `uv run mypy src/<package> tests`, `uv run pytest`, and
`uv run mkdocs build --strict`. Everything runs offline. The generated `ci.yml` runs the same checks
on GitHub Actions for Python 3.11 and 3.13, using the static file (it does not follow the
`python_version` answer).

The checks do not test publishing, deployment, dependency or code security, or behaviour on platforms
other than the one that runs them.

## Customizing

Fork the repository or copy the files under `library/template/`, edit them, and tag your own version.
Keep `pytemplate-pack.toml`, `copier.yml`, `questions.yml`, `library/profile.toml`, and
`components/numba.toml` consistent with the template files.

## License

BSD-3-Clause for the pack, with the original copyright line kept and the pack's copyright line
added; see [LICENSE](LICENSE). The generated project carries the license you choose when you create
it.
