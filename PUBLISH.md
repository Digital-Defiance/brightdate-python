# Publishing `brightdate` to PyPI

## One-time setup

1. Create the GitHub repo: `https://github.com/Digital-Defiance/brightdate-python`
2. Reserve the PyPI project name **`brightdate`** (Digital Defiance org account).
3. Configure **trusted publishing** on PyPI for this repo, or store `PYPI_API_TOKEN` as a GitHub Actions secret.

## First push (maintainers)

From a machine with the `brightdate-python` tree (submodule checkout or standalone clone):

```bash
cd brightdate-python
git init -b main   # skip if already a git repo
git remote add origin https://github.com/Digital-Defiance/brightdate-python.git
git add -A
git commit -m "feat: brightdate 0.1.0 — epoch, convert, format, ISO, btime"
git push -u origin main
git tag -a v0.1.0 -m "brightdate 0.1.0"
git push origin v0.1.0
```

The tag push triggers `.github/workflows/publish.yml` when trusted publishing is configured.

## Manual upload

```bash
pip install build twine
python -m build
twine check dist/*
twine upload dist/*
```

## Version bumps

1. Bump `version` in `pyproject.toml` and `src/brightdate/__init__.py` (`__version__`).
2. Commit, tag `vX.Y.Z`, push tag.
3. Pin BrightVision parent after PyPI release: `brightdate>=X.Y.Z,<X+1` in root `pyproject.toml`.
