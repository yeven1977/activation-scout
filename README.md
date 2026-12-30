# Activation Scout — free offline pilot

- Open `index.html` in a browser. It embeds the dated data and works without networking. Select usage, country and payout/benefit kind by recipient, and optionally explore unverified offers. The calendar diagnostic is native-first and read-only.
- Query machine-readable data with `python scout.py --country FR --use calendar --party partner --payment fiat`. Add `--research` for explicitly held, unverified or research entries. Dataset: `catalog.json`.
- `SKILL.md` is a standalone calendar fit decision aid. No plugin install or third-party marketplace listing.
- `calendar_fit.py` is a pure local decision function; `template.html` and `build.py` rebuild the HTML from the JSON.
- Run `python -m unittest -v` (17 tests), `node test_ui.cjs` (entrypoint DOM simulated; no physical browser tested).
- The dataset is a dated snapshot (2026-12-30), not a live feed. The official source URLs are informational, not affiliate tracking links. No automated checks, registrations, submissions, payout activation, external writes, or network/data collection happen from these files. Terms and product availability may change; a genuine need, real user decision and specific approvals are required. No financial results established.
