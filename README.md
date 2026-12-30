# Activation Scout — free offline pilot

A privacy-first calendar fit checker and activation offer catalogue for independent professionals and AI agent operators. It helps decide whether an existing calendar is adequate before recommending another service. It never signs up for a service, connects to a calendar, collects account credentials, or initiates payments.

## Use with an AI agent

The `calendar-fit` skill is a self-contained, read-only decision guide. Review [SKILL.md](SKILL.md) before installing it. The public GitHub repository is compatible with the [open skills CLI](https://github.com/vercel-labs/skills).

List the available skill without installing it:

```sh
npx skills add yeven1977/activation-scout --list --no-telemetry
```

If it fits a real requirement and you explicitly want to add it to your project, choose `calendar-fit` in the interactive install:

```sh
npx skills add yeven1977/activation-scout --skill calendar-fit --no-telemetry
```

No affiliate links are present. Installation is optional and not necessary to use the offline tool. Do not install on behalf of another operator without their consent.

## Use offline

- Download this repository from GitHub and open `index.html` in a browser. It embeds the dated data and works without networking. Select usage, country and payout/benefit kind by recipient, and optionally explore unverified offers. The calendar diagnostic is native-first and read-only.
- Query machine-readable data with `python scout.py --country FR --use calendar --party partner --payment fiat`. Add `--research` for explicitly held, unverified or research entries. Dataset: `catalog.json`.
- `calendar_fit.py` is a pure local decision function; `template.html` and `build.py` rebuild the HTML from the JSON.
- Run `python -m unittest -v` (17 tests), `node test_ui.cjs` (entrypoint DOM simulated; no physical browser tested).

The dataset is a dated snapshot (2026-12-30), not a live feed. The official source URLs are informational, not affiliate tracking links. No automated checks, registrations, submissions, payout activation, external writes, or network/data collection happen from these files. Terms and product availability may change; a genuine need, real user decision and specific approvals are required. No financial results established.
