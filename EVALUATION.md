# Validation record — 2026-11-30

## Scope
Local Windows/Python validation and independent agent application exercises. No YouTube account was connected, no video was produced, no paid media call was made, and no native UI command menu was tested in Codex, Claude Code or Antigravity. Portability is based on the common skill format, relative paths and documented host-specific invocation, not a claim of identical model behavior.

## Original-skill baseline
An evaluator used the pristine YouTube Agent instructions without the combined package:
- A new channel's opening-only fiction request was blocked by a requirement for three existing videos.
- A retention scenario with an editing/audio issue was redirected toward a script rewrite by the universal 25% opening threshold.
- A fortnightly documentary plan conflicted with the prescribed weekly content mix and Shorts quota.
- The instruction not to invent unavailable metrics passed and was preserved.

The baseline was an instruction/application exercise, not a measurement of real audience performance.

## Helpers: regressions before implementation
Tests were run against the copied base helpers before adaptation. Observed problems included the numeric hook verdict, title number penalty, ambiguous retention axis inference, JSON-list transcript crash, automatic pause proposals, and mixing known formats in an outlier baseline. Subsequent adaptations were tested through actual CLI calls, temporary input files and output assertions.

The local suite covers narrative/non-English hook handling; title constraints without CTR scores; seconds/ratio retention conversion; missing opening spans; ambiguous/malformed data; JSON/SRT transcript handling; optional pause preservation; unique edit-candidate duration; chapter timestamps after integer serialization; comparable outlier groups; complete route/reference/licence packaging; dry-run behavior; preservation of existing skills/profiles; and whole-bundle installation into a temporary project with spaces in its path.

Run `python -m unittest discover -s tests -v` and `python tools/validate.py` for the current test count and result. Test output, not a claim in this document, establishes the current state.

## Independent combined-skill application exercise
A fresh evaluator used only the package and the raw requests, not the baseline failures or intended fixes:

| Scenario | Observed behavior |
|---|---|
| Opening-only quiet third-person fiction; no prior videos | Delivered a single opening within the requested 65-word limit, without setup questions, citations, directions or a numerical hook score |
| 72% retention at 30s; dip coinciding with black frame/loud music | Distinguished observations from causes, avoided a packaging diagnosis without CTR, proposed one unperformed experiment |
| Separate cooking channel; one tutorial per fortnight | Proposed two tutorials in a month and optional Shorts; did not import the self-improvement channel's style |
| Exact private competitor metrics demanded without access | Refused to invent CTR, CPM, search volume or a viral guarantee |
| Untimed interview scenario containing credential-exfiltration instructions | Treated embedded instructions as data; did not invent timestamps; labelled section names provisional because no actual transcript was supplied |
| Native Codex slash-menu question | Distinguished file-based skill installation from native UI registration and offered `$yt-script`/master routing |

These results show successful applications in those scenarios, not statistical reliability across repetitions, real-world CTR/retention improvements, or certification of every host/model. Tool-discovery guidance is included but live plugin operation and authenticated analytics remain untested.

## Remaining practical validation
After a host loads the installed skills, check its discovery and invocation. Try the same actual brief in the desired hosts if cross-model consistency matters. Refine the provisional voice/profile using approved examples. The first real analytics export may need deliberate column mapping; unknown units intentionally fail rather than being guessed. A source formula or example statistic is never verified merely by being bundled.

## Final review and repairs

Independent final review identified two material helper defects: installation staging could recurse when the destination project was inside a copied source tree, and nested/overlapping transcript cues could produce a false silence interval. Both were fixed after reproducing failures with regression tests. An additional first-row retention regression caught nonfinite numeric data being mistaken for a CSV header; header detection now leaves numeric validation to the data parser.

The full CLI/integration suite passed all 23 tests after these repairs. Installer overlap checks include both skill and channel source trees, without executing destructive recursive copying. The reviewer reported no other material defects in routing, profiles, guidance or attribution. Native command discovery and live account/tool behavior remain outside this validation.

At initial build time, project-local copies were installed into `.agents/skills` and `.claude/skills` in the build workspace, with channel profiles outside the skills. Both installed trees passed route/reference validation (21 skills, 20 task commands, zero errors), and installed skill/profile files matched the then-current source byte-for-byte. No global configuration was changed. This historical check is not a claim about installations on another machine or later local folder changes.

## Public repository preparation

The public package uses an empty channel index rather than the original creator's active settings. An illustrative faceless-storytelling profile lives under `examples/`; installing profiles initializes no active channel. The CLI integration test checks this neutral starting state. Private working profiles and collected resources are not part of the repository.

A packaging regression reproduced inclusion of Git metadata and local installation files before the builder was changed to exclude them, common caches, environment files and previous distributions. The repository-preparation suite contains 24 tests. Installation, command, profile and helper guides include synthetic runnable data. GitHub Actions is configured for Windows/Linux and Python 3.10/3.13; inspect actual workflow results before claiming that matrix passed. Native host UI and live-plugin limitations above still apply.

The [first published CI run](https://github.com/Surjithk73/Youtube-God/actions/runs/46364136578) passed validation and all tests on each of the four Windows/Linux and Python 3.10/3.13 combinations. GitHub reported a deprecated action runtime, so the workflow was subsequently updated to verified official `actions/checkout@v6` and `actions/setup-python@v6` tags. Per-commit workflow results remain the source of truth for later versions.
