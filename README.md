# YouTube God

A reusable YouTube guidance package for **research, ideas, storytelling, hooks, scripts, packaging, planning and analytics**. Built for creators working with Codex, Claude Code and Antigravity, across niches and formats.

One shared core plus **20 task commands**. Use a single task when you need it, or ask for guided collaboration. No other skill or paid provider is required by the package. Research tools, connected accounts and model subscriptions are supplied by your AI app, not by this repository.

This package produces guidance, research and drafts. It does not render videos, generate media, upload, publish, schedule posts or change a live channel. It cannot guarantee views, CTR, retention or revenue.

## Start here

1. Download this repository with **Code → Download ZIP** and extract it, or clone it:

   ```sh
   git clone https://github.com/Surjithk73/Youtube-God.git
   cd Youtube-God
   ```

2. Install the **whole bundle** into the folder where you will work on your channel. With Python 3.10+:

   ```sh
   python tools/install.py --project "../my-youtube-workspace" --host all --profiles --dry-run
   python tools/install.py --project "../my-youtube-workspace" --host all --profiles
   ```

   Run these from the extracted/cloned repository root. Replace the project path with your own. `python3` or Windows `py -3` can be used if that is your Python command. No `pip install` is needed. Use `--host codex`, `--host claude` or `--host antigravity` for just one host. `--profiles` creates an empty channel index; omit it if your workspace already has `channels/`.

3. Open **the target workspace**, not just the downloaded repository, in your AI coding app. Start a new conversation if discovery needs refreshing. Invoke a skill using your app's syntax:

   | App | Master | Example task |
   |---|---|---|
   | Codex | `$youtube-god` | `$yt-script Write a 6-minute beginner gardening tutorial.` |
   | Claude Code | `/youtube-god` | `/yt-script Write a 6-minute beginner gardening tutorial.` |
   | Antigravity | Select/mention `youtube-god` | Select/mention `yt-script`, followed by your brief |

   Slash-menu exposure varies by host. These are task skill entry points, not custom Codex slash-menu registrations. Native menus have not been tested across all three apps. A portable fallback is to invoke/read the master skill and include `youtube-god script ...` in your request.

4. Give a useful brief, or create a channel profile:

   ```text
   $yt-channel Create a new channel profile called beginner-gardening.
   It serves first-time balcony gardeners, publishes English tutorials,
   and has capacity for two 6–8 minute videos per month.
   Ask only for anything essential; save the profile in this workspace.
   ```

   Replace `$yt-channel` with `/yt-channel` in Claude Code. A profile is optional: a new channel can get drafts immediately without prior videos or analytics.

See [installation and troubleshooting](docs/INSTALLATION.md) for manual copying, other computers, updates and app differences. The ZIP is a transfer archive; attaching it to a chat does not establish a working skill installation. This repository is not a tested import bundle for the Claude website or every chatbot.

## Commands

Use the prefix your host supports. The names below are also routes understood by the master. Ask `youtube-god help` for a catalogue.

| Command | What it does |
|---|---|
| `youtube-god` | Routes your request to the relevant shared guidance; lists commands with `help` |
| `yt-channel` | Creates, selects, inspects or updates independent channel profiles |
| `yt-voice` | Defines narrator/presenter voice from your preferences or samples |
| `yt-niche` | Evaluates niche demand, competition, opportunities and feasibility |
| `yt-position` | Develops audience promise, differentiation, pillars and identity |
| `yt-ideas` | Generates or prioritizes original video premises and angles |
| `yt-viral` | Studies comparable observed outliers and competitors; no viral forecast |
| `yt-analyze` | Breaks down reference transcripts, videos or packaging within evidence limits |
| `yt-story` | Develops characters, conflict, causal beats and earned endings |
| `yt-hooks` | Creates or critiques spoken openings, narrative hooks and visual hook briefs |
| `yt-script` | Writes or revises outlines, full scripts, narration or a requested portion |
| `yt-package` | Develops paired titles and thumbnail concept briefs |
| `yt-plan` | Builds a feasible production/content plan around actual capacity |
| `yt-shorts` | Adapts longer material into self-contained Shorts |
| `yt-edit` | Suggests script/transcript cuts, rewrites and pacing changes |
| `yt-seo` | Drafts accurate descriptions, tags and search-facing text |
| `yt-chapters` | Drafts useful section labels and checks available timestamps |
| `yt-comment` | Finds audience requests/themes and drafts replies without posting |
| `yt-retention` | Interprets retention curves/exports and proposes a useful test |
| `yt-analytics` | Interprets reach, CTR, engagement, audience and revenue observations |
| `yt-audit` | Produces a prioritized channel review from inspectable evidence |

The [full command reference](docs/COMMANDS.md) explains what to supply, what each command returns, examples and differences between overlapping commands. The machine-readable registry is [commands.json](skills/youtube-god/commands.json).

## How to get useful results

Specify the **audience, premise, format, target length, language and desired output** when known. Add facts/sources for factual work and say whether a story is fictional, factual or dramatized. State production limits that affect feasibility. You can request only an opening, three ideas, a title comparison or a clean narration draft; the skill should honor that boundary.

**Direct mode is the default.** It completes the requested task and asks only material missing questions. Add **“Use guided mode”** to work stage by stage and make choices before moving on.

```text
$yt-hooks Give me four quiet third-person openings for a fictional story
about someone avoiding difficult conversations. No shock tactics.

$yt-script Write only the first 60 spoken words of option two.
Keep visual directions separate.

$yt-package Propose three title/thumbnail pairs for this approved outline.
Explain which promise each pair makes and whether the story fulfills it.

$youtube-god Help me choose my next documentary topic. Use guided mode.
```

For a new video, a possible sequence is **ideas → story/outline → packaging promise → hooks/script → edit review → metadata**. Revisit the title/thumbnail promise as the story changes. After publishing through your separate production tools, use actual observations with retention/analytics. This is a suggested sequence, not a required pipeline.

## Channels, research and limits

The public package starts with **no active channel**. Store channel-specific preferences in the target workspace's `channels/`, outside installed skill folders. Each channel is independent. The [profile guide and examples](docs/CHANNELS.md) explain setup and switching; examples never become defaults automatically.

The agent should discover relevant available plugins/tools for web research, public video analysis and authorized analytics. It follows their host-specific instructions and access rules. This repository supplies neither connectors nor credentials. With no live tools, supply transcripts, screenshots, comments or exports and expect explicit access limits.

Research should distinguish measurements, provider estimates, editorial judgments and untested explanations. Competitor views do not disclose their private CTR or retention. Fiction is welcome when identified; fictional scenes and library examples must not become fabricated factual evidence. Hook and title heuristics are not performance predictions.

## Optional local helpers

Six standard-library Python helpers inspect supplied files. They do not access accounts or modify media:

| Helper | Purpose |
|---|---|
| `skills/yt-script/hookscore.py` | Qualitative wording observations; despite the filename, no success score |
| `skills/yt-package/title.py` | Advisory title/thumbnail wording and length checks |
| `skills/yt-edit/deadair.py` | Reviewable transcript edit candidates with optional pause preservation |
| `skills/yt-retention/retention.py` | Descriptive retention intervals with declared units |
| `skills/yt-chapters/chapters.py` | Provisional chapter boundaries from timed transcripts |
| `skills/yt-viral/swipe.py` | Observed within-channel outlier multiples for comparable samples |

See [helper inputs, examples and limitations](docs/HELPERS.md). Each supports `--help` and `--json`. Python is optional for ordinary AI-guided writing; it is required for the installer, helpers, validator and packaging tools.

## Repository layout

```text
skills/
  youtube-god/        Shared rules, command registry, references, assets and licences
  yt-*/              Twenty task entry points and optional helpers
channels/index.json  Empty index used only when initializing a workspace
examples/            Illustrative profiles; not active personal settings
docs/                Installation, commands, profiles and helper documentation
tools/               Installer, validator and ZIP builder
tests/               Local CLI and integration checks
SOURCES.json         Exact inspected upstream revisions and archive hashes
```

Keep the whole `skills/` bundle together: command folders depend on sibling shared references. Installed `.agents/skills` and `.claude/skills` are copies, not automatic sync. Keep your working channel profiles and exports in a separate workspace; do not commit private data to this public repository.

## Validation and contributing

From the repository root:

```sh
python tools/validate.py --json
python -m unittest discover -s tests -v
python tools/package.py --out "dist/YouTube-God.zip"
```

The ZIP builder refuses an existing output file. It omits Git metadata, local installation folders, caches, environment files and existing ZIPs. Review contents before sharing; it is not a general secret scanner.

See [EVALUATION.md](EVALUATION.md) for tested behavior and remaining limits, and [CONTRIBUTING.md](CONTRIBUTING.md) for changes. GitHub Actions is configured to run validation/tests on Windows and Linux with Python 3.10 and 3.13; a configured matrix is not evidence of a completed run.

## Credits and licence

Based on [Jake Schincariol's youtube-agent-skill](https://github.com/jakeschincariol/youtube-agent-skill), with selected hook references from [Roman Knox's viral-hooks-skill](https://github.com/rediumvex/viral-hooks-skill) and editorial techniques from [Artem Novitckii's content-skills](https://github.com/artemnovitckii/content-skills). Consolidated strategy coverage also draws on user-supplied prompt examples, without redistributing their images or verbatim prompts.

MIT licensed. Preserve [LICENSE](LICENSE), [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) and the [complete upstream notices](skills/youtube-god/licenses/) when redistributing. This is an independent adaptation, not an official YouTube or AI-provider product.
