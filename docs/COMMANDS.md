# Command reference

Each command is a task entry point into the same shared system. In Codex prefix a name with `$`; in Claude Code use `/`. For Antigravity, select/mention the skill supported by that surface. Examples below use **Codex syntax**; change the prefix for your host.

You do not need to run commands in order. Give only the information relevant to your task. A profile can supply known audience, voice and constraints, but is not a prerequisite. All requests support direct completion or **“Use guided mode”**. Requested counts, language and output boundaries override suggested defaults.

## Master and channel setup

### `youtube-god` — route a request or get help

- **Supply:** your goal, optionally a task route or selected channel.
- **Receive:** relevant guidance/draft, or a command catalogue for `help`. It should not start a full production workflow when you only ask for help.
- **Example:** `$youtube-god help`
- **Routed example:** `$youtube-god /yt-hooks Give me three openings for the attached tutorial.`

### `yt-channel` — manage independent channel profiles

- **Supply:** create/select/inspect/update intent, channel ID, known audience, niche, formats and preferences. State whether to save changes.
- **Receive:** the intended channel profile, with confirmed preferences separated from provisional or unknown fields. File updates require authorization and available file tools.
- **Example:** `$yt-channel Create and save a profile called cooking-basics. English tutorials for first-time home cooks, two videos per month. Leave unknown preferences blank.`
- **Limit:** it does not create or alter a YouTube account. See [profiles](CHANNELS.md).

### `yt-voice` — define narrator/presenter voice

- **Supply:** writing, transcripts, voice-note text or explicit style preferences. Say whether this is your own speaking voice or a fictional narrator.
- **Receive:** grounded or explicitly provisional voice guidance, optionally a sample and approved profile update.
- **Example:** `$yt-voice From these two narration samples, describe sentence rhythm, point of view and emotional range. Propose a short voice guide; do not save it yet.`
- **Limit:** it does not synthesize or clone audio, and prior videos are not mandatory.

## Research and strategy

### `yt-niche` — validate or narrow a niche

- **Supply:** candidate niche(s), intended audience/market if known, goals, skills and production limits.
- **Receive:** an evidence-supported pursue/narrow/test/set-aside recommendation, considering demand, competition, underserved needs, feasibility, durability and relevant monetization routes. Missing evidence stays explicit.
- **Example:** `$yt-niche Compare balcony gardening and indoor plant troubleshooting for a solo creator making two illustrated tutorials per month. Use accessible current evidence and recommend a small validation test.`
- **Limit:** no invented market size, CPM or certainty about commercial success.

### `yt-position` — define the channel's promise

- **Supply:** niche, audience, creator strengths, existing positioning and references when available.
- **Receive:** a differentiated audience promise, positioning statement and useful pillars; names, description, storytelling approach or visual-identity briefs when requested.
- **Example:** `$yt-position Position a beginner history channel around ordinary people's decisions. Give me a promise, three pillars and a tone guide; no channel names yet.`
- **Difference:** niche validation asks whether/where to enter; positioning defines why a particular viewer would choose this channel.

### `yt-ideas` — generate and prioritize premises

- **Supply:** channel/audience, number of ideas, topic boundaries, formats, available resources and research material.
- **Receive:** distinct feasible concept cards or the requested shortlist, with a premise, original angle, hook/payoff direction, evidence and uncertainty where useful. Priorities are editorial judgments.
- **Example:** `$yt-ideas Give me five 7-minute science explainer premises about everyday friction. Each needs a demonstration feasible with household objects.`
- **Difference:** ideas develops original concepts; `yt-viral` studies observed comparables that may inform them.

### `yt-viral` — study outliers and competitors

- **Supply:** niche, reference channels/videos or a metadata sample, relevant time window, market and format.
- **Receive:** a bounded comparable sample, observed outliers, packaging/story patterns and original opportunities. Typical uploads and limitations matter alongside hits.
- **Example:** `$yt-viral Study these three channels' recent long-form uploads. Compare breakout videos with typical ones of similar age and suggest two original angles I could produce.`
- **Limit:** the name is shorthand for outlier research, not a viral prediction. Exact competitor CTR, retention and earnings are not inferred from views.

### `yt-analyze` — learn from a reference

- **Supply:** video URL, transcript, thumbnail, screenshots or another inspectable artifact; identify the aspect you want studied.
- **Receive:** structural observations, evidence limits and transferable techniques. A transcript can support wording/structure analysis; visual or audio claims need those modalities.
- **Example:** `$yt-analyze Analyze this timed interview transcript for opening promise, question progression and earned payoff. Suggest techniques for an original episode without copying wording.`
- **Difference:** this is a reference breakdown, not automatically a channel-wide competitor study or performance diagnosis.

## Story, writing and packaging

### `yt-story` — develop the narrative

- **Supply:** premise, factual/fictional/dramatized status, viewer, format, intended emotional/learning payoff and known story beats.
- **Receive:** a treatment, protagonist/conflict development, causal beat map or requested narrative revision.
- **Example:** `$yt-story Develop a fictional 8-minute story about a caretaker who never asks for help. Give me six causal beats and an earned ending; avoid a motivational lecture.`
- **Difference:** story establishes what happens and why it matters; `yt-script` turns material into the requested spoken/written form.

### `yt-hooks` — create or critique openings

- **Supply:** premise, title/thumbnail promise if known, viewer, opening style and desired number or critique scope.
- **Receive:** requested spoken/narrative openings, visual hook briefs, or a precise qualitative audit. Libraries are inspiration, not mandatory formulas.
- **Example:** `$yt-hooks Write four understated openings for this documentary outline. Each should establish the central question within 50 words, without manufactured shock.`
- **Limit:** no performance score, automatic winner or assumption that quiet third-person openings are weak.

### `yt-script` — write or revise the requested script

- **Supply:** audience, topic/outline, format, target length, language, voice, truth mode and desired output boundary. Provide sources for factual material where possible.
- **Receive:** the requested outline, full script, clean narration, opening or revision. Runtime estimates disclose assumptions. Production notes can be separate.
- **Example:** `$yt-script Write a 6-minute English tutorial from this approved outline. Use plain spoken language and keep demonstration directions separate from narration.`
- **Scope example:** `$yt-script Rewrite only the first 80 words. Keep the rest unchanged.`
- **Limit:** a new channel needs no history. Fiction is allowed but must not become invented personal biography or factual evidence.

### `yt-package` — pair titles with thumbnail concepts

- **Supply:** premise/outline/script, viewer, known constraints, current packaging or reference images.
- **Receive:** requested title/thumbnail concept pairs or an audit, explaining each pair's promise and fit with the actual video. Title-only requests remain title-only.
- **Example:** `$yt-package Give me three title/thumbnail pairs for this gardening tutorial. The thumbnails must work without a face. Recommend a pair and explain what the opening must deliver.`
- **Limit:** thumbnail briefs are text guidance; this package does not render images. Editorial scores are not predicted CTR.

### `yt-edit` — improve pacing and clarity

- **Supply:** script, transcript or timed captions; explain the intended tone and what should be preserved.
- **Receive:** proposed cuts/rewrites and pacing notes, using actual timing when present. Candidate cuts require review against the audio/visual edit.
- **Example:** `$yt-edit Tighten this narration while preserving its quiet pace and intentional pauses. Return a revised draft plus a short explanation of significant changes.`
- **Limit:** it does not alter media. A transcript gap alone does not prove dead air.

## Planning and supporting material

### `yt-plan` — make a feasible production plan

- **Supply:** approved ideas, available hours/budget/team, cadence, dependencies, publishing goals and known dates.
- **Receive:** a workable plan/calendar, production dependencies and tradeoffs. Output cadence follows actual capacity rather than imposed quotas.
- **Example:** `$yt-plan Plan the next month for two documentary videos. I have six hours each week and no animator. Show research, writing and production handoff stages.`
- **Limit:** a calendar is guidance; it does not schedule uploads or create external tasks automatically.

### `yt-shorts` — create standalone adaptations

- **Supply:** longer script/transcript/video and desired count, length, audience and production constraints.
- **Receive:** adaptation candidates with their own openings, context and payoffs; timing is measured only when suitable media/timestamps exist.
- **Example:** `$yt-shorts Find two self-contained Shorts in this tutorial transcript. Each needs a clear payoff without requiring viewers to watch the long video.`
- **Limit:** adapting wording/structure is not clipping/rendering a file. A Short should not be an unresolved teaser by default.

### `yt-seo` — draft search-facing text

- **Supply:** actual video content, audience/language, description requirements, verified links and keyword evidence if available.
- **Receive:** accurate descriptions, relevant tags or search-oriented title angles as requested; pasteable text separate from uncertain research notes.
- **Example:** `$yt-seo Draft a concise description and relevant disambiguation tags for this balcony tomato tutorial. Use only these supplied resource links.`
- **Limit:** no ranking guarantee, fabricated search volume or keyword stuffing. It does not update live metadata.

### `yt-chapters` — draft navigation labels

- **Supply:** timed transcript/audio-derived boundaries, or an untimed script with an explicit request for provisional sections.
- **Receive:** useful chapter labels and actual timestamps where justified; estimates are labelled. Check semantic boundaries and spoilers.
- **Example:** `$yt-chapters Turn this SRT into a pasteable chapter list. Avoid revealing the final answer in the labels and flag uncertain boundaries.`
- **Limit:** an untimed script cannot establish exact timestamps; structural checks do not guarantee platform display/eligibility.

### `yt-comment` — understand audience feedback

- **Supply:** comment export, excerpts or accessible video references, plus the desired synthesis/reply task.
- **Receive:** themes, viewer questions, objections and useful angles; reply drafts when requested, with identities omitted where unnecessary.
- **Example:** `$yt-comment Group these anonymized comments into repeated questions and objections, then propose three video angles. Do not draft replies.`
- **Limit:** comments are a self-selected sample, not proof of the entire audience's sentiment. Replies are not posted.

## Performance and review

### `yt-retention` — interpret the retention curve

- **Supply:** retention export/chart, video duration and available transcript/edit context. Declare units when ambiguous.
- **Receive:** measured changes and intervals, plausible explanations and a useful proposed experiment. Causes remain hypotheses without supporting evidence.
- **Example:** `$yt-retention Analyze this seconds/percent CSV with the timed transcript. The opening contains a long black frame; separate observations from explanations and suggest one test.`
- **Limit:** no universal healthy threshold and no assumption that the script caused every drop.

### `yt-analytics` — interpret broader performance

- **Supply:** authorized channel data/exports, date range, video age, format, traffic sources, relevant comparisons and the decision you face.
- **Receive:** observed performance, uncertainty, possible explanations and a measurable next experiment. Missing private data remains missing.
- **Example:** `$yt-analytics Compare these two long-form videos at seven days after publication. Account for traffic-source differences before recommending a packaging experiment.`
- **Difference:** retention focuses on viewing progression; analytics considers discovery, engagement, audience and other supplied metrics together.

### `yt-audit` — prioritize channel improvements

- **Supply:** intended audience/promise, a representative video sample, available analytics, production constraints and goals.
- **Receive:** evidence-backed strengths, gaps and prioritized actions, separating inspectable problems from items requiring more data or testing.
- **Example:** `$yt-audit Review these six videos and their supplied analytics against my channel promise. Prioritize three changes feasible within my current schedule.`
- **Limit:** a public page alone cannot support a complete private-performance audit; fewer artifacts means a narrower assessment.

## Choosing between overlapping commands

| Need | Start with |
|---|---|
| Decide which niche is worth testing | `yt-niche` |
| Define how this channel differs | `yt-position` |
| Generate original episode premises | `yt-ideas` |
| Investigate observed successful comparables | `yt-viral` |
| Break down one source's structure or technique | `yt-analyze` |
| Repair the story's cause/effect or ending | `yt-story` |
| Improve only the opening | `yt-hooks` |
| Write the actual narration | `yt-script` |
| Diagnose a retention curve | `yt-retention` |
| Assess broader supplied metrics | `yt-analytics` |
| Prioritize changes across the channel | `yt-audit` |

If you are unsure, state the problem to `youtube-god`; it should choose relevant guidance without making you run every command. Tool access and current evidence, rather than the command name, determine the certainty and scope of the result.
