# Contributing

Keep this package useful across niches, formats, languages and AI coding hosts. Preserve requested scope, independent channel profiles and honest evidence limits. A new channel should not need three existing videos, mandatory Shorts quotas or a prescribed hook formula to receive useful work.

## Where to change things

- Shared behavior: `skills/youtube-god/SKILL.md` and the relevant `references/` file.
- Routing: `skills/youtube-god/commands.json` and the matching `skills/yt-*/SKILL.md` entry point.
- Local helpers: the existing Python file under its task folder.
- Public setup and examples: root `README.md`, `docs/` and `examples/`.

Avoid duplicating shared rules into twenty entry points. Keep the complete sibling bundle and upstream licence notices intact. Do not add a mandatory paid plugin or turn this into a renderer/publisher without an explicitly reviewed scope change.

## Validate changes

Python 3.10+ and the standard library are enough:

```sh
python tools/validate.py --json
python -m unittest discover -s tests -v
python tools/install.py --project "../throwaway-workspace" --host all --profiles --dry-run
```

For changed parsing or installer behavior, add a regression using temporary input and verify the relevant CLI behavior. For instruction changes, try realistic requests and inspect the response: structural validation alone cannot establish good judgment. Document whether a result came from local tests, model application exercises, native host testing or live tool access.

Before sharing a ZIP, inspect its contents and preserve notices. Before committing, inspect the staged files and diff. Do not submit private channel profiles, account data, credentials or third-party materials without redistribution rights.

Report issues with the host/version, relevant command, minimal anonymized input and expected versus observed result. For proposed improvements, explain which actual creator task becomes easier or more reliable.
