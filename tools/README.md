# Profile artwork tools

- `build_assets.py` regenerates the hero, section rules, project wordmarks, stack icons, and numeral outlines. It requires `fonttools` and `uharfbuzz`; the OFL fonts are included under `tools/fonts/`.
- `build_activity.py` uses only the Python standard library. It reads GitHub's GraphQL API and writes `assets/habits-light.svg` and `assets/habits-dark.svg`. The scheduled workflow runs it daily.
- `build_readmes.py` renders all four language READMEs from one content source. Edit its content dictionaries rather than editing one language in isolation.
- `preview.html` is a local GitHub-column preview. Serve the repository root and open `tools/preview.html`; use the Light and Dark buttons to inspect both themes.

From the repository root, regenerate the static artwork and localized READMEs with:

```sh
uv run --with fonttools --with uharfbuzz python tools/build_assets.py
python3 tools/build_readmes.py
```

Refresh the activity drawing with `python3 tools/build_activity.py assets` while `gh` is authenticated, or with `GITHUB_TOKEN` set.

The activity drawing is explicitly a sample: GitHub's commit-history API returns at most 100 commits per repository, and the graph says so in its caption and description.
