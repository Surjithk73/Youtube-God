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

Use the prefix your host supports, then describe the job in ordinary language. For example, `$yt-hooks Give me three openings for this outline` asks for a specific writing task. You do not need to memorize flags or run every command in sequence. The names below are also routes understood by the master. Ask `youtube-god help` for a catalogue.

| Command | When to use it | What it helps you produce |
|---|---|---|
| [`youtube-god`](docs/COMMANDS.md#youtube-god) | You know the problem but are unsure which command fits | Routes the request to the relevant guidance. `help` lists the available tasks; guided mode helps you make decisions stage by stage. |
| [`yt-channel`](docs/COMMANDS.md#yt-channel) | You are starting a channel, switching channels or changing saved preferences | A separate profile for each channel's audience, niche, language, formats and constraints. It manages workspace settings, not your YouTube account. |
| [`yt-voice`](docs/COMMANDS.md#yt-voice) | Your scripts sound inconsistent or you want to define a narrator | A writing guide covering tone, sentence rhythm, vocabulary and point of view, grounded in your preferences or samples. It guides wording rather than generating audio. |
| [`yt-niche`](docs/COMMANDS.md#yt-niche) | You are deciding whether a subject area is worth pursuing | A recommendation based on available demand, competition, underserved needs and production feasibility, with uncertainties and a practical validation test. |
| [`yt-position`](docs/COMMANDS.md#yt-position) | You have a niche but need a reason viewers should choose your channel | A clear audience promise, a distinctive angle and recurring topic categories. Optional names, descriptions and visual-identity guidance support that direction. |
| [`yt-ideas`](docs/COMMANDS.md#yt-ideas) | You need original episode concepts or help choosing between them | Video premises with a viewer need, distinctive angle, possible hook and payoff, and feasible production approach. Can prioritize a supplied list instead of generating more ideas. |
| [`yt-viral`](docs/COMMANDS.md#yt-viral) | You want to investigate what is performing unusually well in a niche | A comparison of stronger and typical uploads, observed patterns and opportunities for original work. It studies outliers; it does not predict virality. |
| [`yt-analyze`](docs/COMMANDS.md#yt-analyze) | You want to learn from a particular video, transcript or thumbnail | A breakdown of inspectable elements such as the opening, structure, pacing or visual promise, plus techniques you can adapt without copying the source. |
| [`yt-story`](docs/COMMANDS.md#yt-story) | An idea needs a stronger conflict, progression or ending | A treatment or beat map explaining what happens, why each event leads to the next, and how the ending fulfills the setup. Useful before drafting narration. |
| [`yt-hooks`](docs/COMMANDS.md#yt-hooks) | You need a compelling opening or want to improve one you have | Opening variants or a focused critique of curiosity, clarity, stakes and promise. Can cover spoken wording and visual concepts without rewriting the full video. |
| [`yt-script`](docs/COMMANDS.md#yt-script) | You are ready to write or revise the actual video | An outline, complete script, clean narration or only the portion requested. Audience, language, voice, truth mode and target runtime shape the draft. |
| [`yt-package`](docs/COMMANDS.md#yt-package) | You need a title and thumbnail that communicate the video's appeal together | Title/thumbnail concept pairs with explanations of their promise and fit with the content. It can also review existing packaging or focus on titles alone. |
| [`yt-plan`](docs/COMMANDS.md#yt-plan) | You need to turn ideas into a realistic production schedule | A plan showing tasks, dependencies and publishing cadence within your time, budget and team capacity. It drafts a schedule without scheduling uploads. |
| [`yt-shorts`](docs/COMMANDS.md#yt-shorts) | You want to adapt a longer piece into shorter videos | Standalone Short concepts or scripts with enough context, a fresh opening and a complete payoff. It recommends adaptations without cutting or rendering media. |
| [`yt-edit`](docs/COMMANDS.md#yt-edit) | A draft feels repetitive, confusing, slow or uneven | Proposed cuts, rewrites and pacing notes that preserve the intended tone. Timed transcripts can support reviewable cut suggestions, while meaningful pauses can remain. |
| [`yt-seo`](docs/COMMANDS.md#yt-seo) | Your content is settled and you need descriptions or search-facing text | Accurate, pasteable descriptions, relevant tags and search-oriented wording when useful. Available keyword evidence can inform the draft; rankings are not guaranteed. |
| [`yt-chapters`](docs/COMMANDS.md#yt-chapters) | Viewers need navigation through a longer video | A timestamp/title list based on actual section boundaries, or provisional section labels for untimed material. Exact timings need timed evidence. |
| [`yt-comment`](docs/COMMANDS.md#yt-comment) | You want to understand viewer questions, complaints or requests | Audience themes, unanswered questions, possible video angles and optional reply drafts from accessible comments. It does not post replies. |
| [`yt-retention`](docs/COMMANDS.md#yt-retention) | You want to understand where viewers keep watching or leave | A reading of the supplied retention curve, relevant script/edit context and a proposed experiment. Observed drops are separated from possible causes. |
| [`yt-analytics`](docs/COMMANDS.md#yt-analytics) | You need to interpret performance beyond one retention curve | An assessment of supplied reach, clicks, viewing, engagement, audience or revenue data, with suitable comparisons and a measurable next test. |
| [`yt-audit`](docs/COMMANDS.md#yt-audit) | You want a broader review and a short list of priorities | An evidence-based assessment across channel promise, content, packaging and supplied performance data, prioritizing feasible improvements rather than isolated tweaks. |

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
