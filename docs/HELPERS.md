# Optional local helpers

These are file-inspection tools, not YouTube integrations. Python 3.10+ and its standard library are enough. Run the examples from the repository root; in an installed workspace resolve each helper under `.agents/skills/` or `.claude/skills/` instead. Quote file paths containing spaces.

Each helper accepts `--help` and `--json`. JSON output is intended for inspection/integration, not a guarantee of performance. Input errors normally return a nonzero exit code; some domain checks are reported inside the JSON, so inspect fields such as `valid`, `issues` and `warnings` as well. No helper renders, edits or uploads media.

Files under [examples/data](../examples/data/) contain **synthetic demonstration data**, not measured audience results. They let you try the examples without supplying account data.

## Hook observations — `hookscore.py`

```sh
python skills/yt-script/hookscore.py --hook "Every evening, she set a second place at the table." --style narrative --language en --json
```

Alternatively supply a UTF-8 text file with one hook per line. `--style` accepts `narrative`, `direct`, `explainer` or `short`; `--language` declares the content language (default `en`).

Returns word counts, observable English wording signals where applicable, possible formula labels and review questions. Non-English input does not receive English signal scoring. The historical filename is retained for compatibility: **there is no numerical success score, performance prediction or automatic winner**. Formula examples are illustrative and unverified; their factual claims are not sources.

## Title/thumbnail wording — `title.py`

```sh
python skills/yt-package/title.py --title "Why Your Balcony Tomatoes Stop Growing" --thumb "One overlooked cause" --json
```

Alternatively supply a UTF-8 title file, one title per line; `--thumb` is optional thumbnail **text**, not an image path. Returns a JSON list with character count, `issues`, advisory wording overlap/readability notes and limitations. It does not inspect images or predict CTR. A number, date or name is not required. The stored platform length check must be checked against current official rules when it affects publishing.

## Transcript edit candidates — `deadair.py`

```sh
python skills/yt-edit/deadair.py examples/data/narration.srt --preserve-pauses --language en --json
```

Accepts timestamped SRT/VTT or Whisper-style JSON, either a list of segments or an object with a `segments` list:

```json
{"segments": [{"start": 0, "end": 2.5, "text": "Spoken words here."}]}
```

Times are finite, nonnegative seconds, with end after start. An untimed text script is not a timestamped input. JSON segments with only numeric spoken text remain spoken content.

`--preserve-pauses` suppresses pause candidates. Otherwise `--floor` sets a gap threshold in seconds (default `0.45`), not an instruction to cut every gap. The helper also proposes English filler/repeated-opening candidates. Inspect all candidates against the media; pauses may carry emotional, musical or demonstration meaning. Nested cues are treated as covered speech when detecting gaps.

Output includes `cuts`, `requires_review: true`, unique candidate interval duration (`removed`) and an estimated remainder (`out`). Duration is based on transcript end, not full media length. These are potential review intervals, not approved cuts.

## Retention observations — `retention.py`

```sh
python skills/yt-retention/retention.py examples/data/retention-seconds.csv --axis seconds --values percent --duration 60 --transcript examples/data/narration.srt --json
```

CSV needs position and retention columns. Explicit supported headers can help identify units; ambiguous units intentionally fail rather than being guessed.

```csv
seconds,retention_percent
0,100
15,88
30,72
```

| Option | Meaning |
|---|---|
| `--axis seconds` | Position values are elapsed seconds |
| `--axis percent` | Position values are 0–100% of video duration |
| `--axis ratio` | Position values are 0–1 of video duration |
| `--values percent` | Retention values are percentage units, e.g. `72` |
| `--values ratio` | Retention values are fractions, e.g. `0.72` |
| `--duration SECONDS` | Actual positive video duration; required for percent/ratio position axes |
| `--transcript FILE` | Optional timed transcript for adjacent wording context |

Both unit options default to `auto`, using identifiable headers. With two unlabelled numeric columns, specify both. For an export headed `elapsedVideoTimeRatio,audienceWatchRatio`, supply the actual `--duration`; both axes use ratios. Exports with other column layouts may need preprocessing or explicit units. Duplicate positions and nonfinite/negative data are rejected. Retention values may exceed 100%; they are not clamped.

Returns interpolated 30-second retention only within covered data, opening change only when start and 30 seconds are supported, and ranked observed decline intervals with available transcript context. Missing opening spans remain missing. These are not exact viewer exit times or causal explanations. The tool does not label a curve healthy/unhealthy using a universal threshold.

## Provisional chapters — `chapters.py`

```sh
python skills/yt-chapters/chapters.py examples/data/narration.srt --target 4 --json
```

Accepts the same timed transcript formats as `deadair.py`. `--target` is the desired maximum count (default `7`), not a promise that the transcript supports that many useful chapters.

The heuristic considers gaps and word changes, then validates integer timestamps: first entry at zero, at least three entries, and at least ten seconds per chapter. Output includes `valid` and provisional `draft_title` values derived from transcript text. Retitle and review semantic boundaries/spoilers yourself. Structural validity does not prove that YouTube will display chapters or that the account meets current eligibility rules.

## Comparable outliers — `swipe.py`

```sh
python skills/yt-viral/swipe.py examples/data/videos.json --min 2 --format long-form --json
```

Accepts a list of video objects or an object with `videos: [...]`. Each usable entry needs `channel` and nonnegative observed `views`; helpful fields are `title`, `url`, explicit `format` and a user-defined comparable `age_bucket`.

```json
{"channel":"Example","title":"A tutorial","views":1200,"format":"long-form","age_bucket":"first-7-days"}
```

Use the same `age_bucket` only for observations collected at genuinely comparable ages; a label cannot make lifetime views age-matched. Known formats and supplied age buckets are grouped separately. Duration does not automatically identify a Short. Missing views are skipped, not replaced with zero.

Groups require at least four usable observations and a positive median. `--min` is the minimum observed views/median multiple to include (default `2`); `--format` filters the explicit field. Output includes outliers, group sample sizes/medians, skipped groups/rows and warnings. Four observations are a minimal heuristic, not a representative sample guarantee. Hand-picked winners cannot establish a typical baseline. Multiples are descriptive, not causal explanations or forecasts.

## Package tools

```sh
python tools/validate.py --json
python tools/install.py --project "../test-workspace" --host all --profiles --dry-run
python tools/package.py --out "dist/YouTube-God.zip"
```

`validate.py` checks skill entry points, registry routes, linked references, Python syntax and bundled notices. It does not prove that AI output is correct. `install.py` is documented in [installation](INSTALLATION.md). `package.py` creates a new ZIP and prints its SHA-256 digest; it refuses overwrite and omits Git metadata, local installation directories, common caches, `.env*` files and existing ZIPs. It does not inspect arbitrary file contents for private data. Keep personal work outside the source repository and review the archive before redistribution.
