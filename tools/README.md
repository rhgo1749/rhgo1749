# Profile artwork tools

- `build_assets.py` regenerates the hardware datasheet hero plate, section headers, entry plates, core stack strip, and `tools/mono_glyphs.json`. It requires `fonttools` and `uharfbuzz`; the bundled OFL fonts (`Space Grotesk` and `IBM Plex Mono`) live under `tools/fonts/`.
- `build_activity.py` uses only the Python standard library. It reads GitHub's GraphQL API and writes `assets/habits-light.svg` and `assets/habits-dark.svg` (24-hour KST commit spectrum and public-repository language bar). The scheduled workflow runs it daily.
- `build_readmes.py` renders all four language READMEs (`README.md`, `README.ko.md`, `README.zh.md`, `README.ja.md`) from one content source.
- `preview.html` is a local GitHub-column preview. Serve the repository root and open `tools/preview.html`; use the Light and Dark buttons to inspect both themes.

From the repository root, regenerate the static artwork and localized READMEs with:

```sh
uv run --with fonttools --with uharfbuzz python tools/build_assets.py
python3 tools/build_readmes.py
```

Refresh the telemetry panel with `python3 tools/build_activity.py assets` while `gh` is authenticated, or with `GITHUB_TOKEN` set.

The activity spectrum is explicitly a sample: GitHub's commit-history API returns at most 100 commits per repository, and the chart says so in its caption and description.
