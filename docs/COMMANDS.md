# Command reference

Each command is a task entry point into the same shared system. In Codex prefix a name with `$`; in Claude Code use `/`. For Antigravity, select/mention the skill supported by that surface. Examples below use **Codex syntax**; change the prefix for your host.

You do not need to run commands in order. Give only the information relevant to your task. A profile can supply known audience, voice and constraints, but is not a prerequisite. All requests support direct completion or **“Use guided mode”**. Requested counts, language and output boundaries override suggested defaults.

## Writing your request

A command selects the kind of help you want; the words after it explain the actual job. You can paste material into the conversation or point to a file the agent can access. A URL is useful only to the extent the app can inspect its content. Replace references such as "this outline" or "these three channels" in the examples with your own material or links.

For most creative tasks, a useful brief contains the audience, topic, format, target length, desired tone and output you want now. For analysis, include the source material and the decision you are trying to make. You do not need to complete every profile field before getting started; unknowns should be asked about only when they materially affect the work.

```text
$yt-script Write only the opening of a 7-minute fictional story for adults
who feel behind in life. Use a calm third-person narrator. Keep it under
80 spoken words and put any visual suggestions after the narration.
```

This selects scriptwriting, gives enough context for a draft and limits the deliverable to an opening. Adding "Use guided mode" asks for collaboration at relevant decisions instead of a completed draft immediately. Outputs described below are possibilities within each task, not a requirement to include every item in every response.

## Master and channel setup

<a id="youtube-god"></a>

### `youtube-god` — route a request or get help

Start here when your request crosses several tasks or you do not know their names. For example, "My videos get views but viewers leave early" may call for retention evidence before anyone recommends a new title. The master selects the relevant guidance from the package; it can also explain a possible workflow without making you complete every stage.

- **Supply:** your goal, optionally a task route or selected channel.
- **Receive:** relevant guidance/draft, or a command catalogue for `help`. It should not start a full production workflow when you only ask for help.
- **Example:** `$youtube-god help`
- **Routed example:** `$youtube-god /yt-hooks Give me three openings for the attached tutorial.`

<a id="yt-channel"></a>

### `yt-channel` — manage independent channel profiles

Use this to establish which channel the agent is working on and what it should remember about that project. A cooking tutorial channel and a fictional history channel can have different audiences, voice and production limits. A saved profile reduces repeated explanations, while fields you have not decided remain unknown. Selecting a profile should not silently copy another channel's preferences.

- **Supply:** create/select/inspect/update intent, channel ID, known audience, niche, formats and preferences. State whether to save changes.
- **Receive:** the intended channel profile, with confirmed preferences separated from provisional or unknown fields. File updates require authorization and available file tools.
- **Example:** `$yt-channel Create and save a profile called cooking-basics. English tutorials for first-time home cooks, two videos per month. Leave unknown preferences blank.`
- **Limit:** it does not create or alter a YouTube account. See [profiles](CHANNELS.md).

<a id="yt-voice"></a>

### `yt-voice` — define narrator/presenter voice

Use this when you can describe the feel you want but struggle to reproduce it across scripts. The result turns preferences or samples into writing choices: how formal the narrator sounds, how long sentences tend to be, whether humor fits, and which expressions to avoid. You can then use the guide in script requests. A provisional voice can be developed before you have published anything.

- **Supply:** writing, transcripts, voice-note text or explicit style preferences. Say whether this is your own speaking voice or a fictional narrator.
- **Receive:** grounded or explicitly provisional voice guidance, optionally a sample and approved profile update.
- **Example:** `$yt-voice From these two narration samples, describe sentence rhythm, point of view and emotional range. Propose a short voice guide; do not save it yet.`
- **Limit:** it does not synthesize or clone audio, and prior videos are not mandatory.

## Research and strategy

<a id="yt-niche"></a>

### `yt-niche` — validate or narrow a niche

A niche is the subject area and viewer need your channel will repeatedly serve. This command helps you decide whether to explore it, narrow it or test a different direction before investing in production. It weighs available evidence alongside your ability to make the videos. A useful recommendation might favor a specific beginner problem over a broad category, with reasons and a small test to reduce uncertainty.

- **Supply:** candidate niche(s), intended audience/market if known, goals, skills and production limits.
- **Receive:** an evidence-supported pursue/narrow/test/set-aside recommendation, considering demand, competition, underserved needs, feasibility, durability and relevant monetization routes. Missing evidence stays explicit.
- **Example:** `$yt-niche Compare balcony gardening and indoor plant troubleshooting for a solo creator making two illustrated tutorials per month. Use accessible current evidence and recommend a small validation test.`
- **Limit:** no invented market size, CPM or certainty about commercial success.

<a id="yt-position"></a>

### `yt-position` — define the channel's promise

Positioning explains who the channel serves, what those viewers can expect, and why its approach is worth choosing. "History" names a topic; "history told through ordinary people's difficult decisions" describes a more specific approach. Content pillars are recurring topic categories that support that promise. Use this direction to judge whether future ideas, writing and visual choices belong on the channel.

- **Supply:** niche, audience, creator strengths, existing positioning and references when available.
- **Receive:** a differentiated audience promise, positioning statement and useful pillars; names, description, storytelling approach or visual-identity briefs when requested.
- **Example:** `$yt-position Position a beginner history channel around ordinary people's decisions. Give me a promise, three pillars and a tone guide; no channel names yet.`
- **Difference:** niche validation asks whether/where to enter; positioning defines why a particular viewer would choose this channel.

<a id="yt-ideas"></a>

### `yt-ideas` — generate and prioritize premises

Use this before drafting when you need something worth making, or when a backlog has become difficult to choose from. A premise explains the video's central question, situation or claim; an angle gives it a particular perspective. The command develops these beyond working titles and considers whether the payoff and production approach are feasible. It can compare your existing ideas without generating a new list.

- **Supply:** channel/audience, number of ideas, topic boundaries, formats, available resources and research material.
- **Receive:** distinct feasible concept cards or the requested shortlist, with a premise, original angle, hook/payoff direction, evidence and uncertainty where useful. Priorities are editorial judgments.
- **Example:** `$yt-ideas Give me five 7-minute science explainer premises about everyday friction. Each needs a demonstration feasible with household objects.`
- **Difference:** ideas develops original concepts; `yt-viral` studies observed comparables that may inform them.

<a id="yt-viral"></a>

### `yt-viral` — study outliers and competitors

An outlier is an upload that performed unusually well against an appropriate comparison, such as similar uploads on the same channel observed at similar ages. This command investigates examples and ordinary uploads to identify possible audience interests or format patterns. You can use the findings as evidence for new ideas, while keeping explanations of success provisional. Public view counts alone cannot establish why a video worked.

- **Supply:** niche, reference channels/videos or a metadata sample, relevant time window, market and format.
- **Receive:** a bounded comparable sample, observed outliers, packaging/story patterns and original opportunities. Typical uploads and limitations matter alongside hits.
- **Example:** `$yt-viral Study these three channels' recent long-form uploads. Compare breakout videos with typical ones of similar age and suggest two original angles I could produce.`
- **Limit:** the name is shorthand for outlier research, not a viral prediction. Exact competitor CTR, retention and earnings are not inferred from views.

<a id="yt-analyze"></a>

### `yt-analyze` — learn from a reference

Choose a source and a question you want to understand: how an opening sets up a mystery, how an interview builds toward an answer, or how a thumbnail communicates the premise. The response should connect observations to inspectable moments or elements and explain how you could apply the technique to original work. The depth depends on whether the agent can inspect text, images, audio or video.

- **Supply:** video URL, transcript, thumbnail, screenshots or another inspectable artifact; identify the aspect you want studied.
- **Receive:** structural observations, evidence limits and transferable techniques. A transcript can support wording/structure analysis; visual or audio claims need those modalities.
- **Example:** `$yt-analyze Analyze this timed interview transcript for opening promise, question progression and earned payoff. Suggest techniques for an original episode without copying wording.`
- **Difference:** this is a reference breakdown, not automatically a channel-wide competitor study or performance diagnosis.

## Story, writing and packaging

<a id="yt-story"></a>

### `yt-story` — develop the narrative

Use this when you know the topic or lesson but the sequence feels flat, disconnected or unearned. A beat map describes the events or discoveries that change the situation; a causal arc explains how one leads to another. For fiction this may involve a character's choices and consequences. For factual material it can organize documented events or discoveries without inventing scenes as evidence.

- **Supply:** premise, factual/fictional/dramatized status, viewer, format, intended emotional/learning payoff and known story beats.
- **Receive:** a treatment, protagonist/conflict development, causal beat map or requested narrative revision.
- **Example:** `$yt-story Develop a fictional 8-minute story about a caretaker who never asks for help. Give me six causal beats and an earned ending; avoid a motivational lecture.`
- **Difference:** story establishes what happens and why it matters; `yt-script` turns material into the requested spoken/written form.

<a id="yt-hooks"></a>

### `yt-hooks` — create or critique openings

A hook gives viewers an early reason to keep watching, such as a recognizable problem, unanswered question or consequential choice. It should match the expectation created by the title and thumbnail and lead toward something the video actually delivers. Use this command to explore different opening approaches or identify why an existing one is unclear. Quiet curiosity and emotional recognition are available alongside more direct openings.

- **Supply:** premise, title/thumbnail promise if known, viewer, opening style and desired number or critique scope.
- **Receive:** requested spoken/narrative openings, visual hook briefs, or a precise qualitative audit. Libraries are inspiration, not mandatory formulas.
- **Example:** `$yt-hooks Write four understated openings for this documentary outline. Each should establish the central question within 50 words, without manufactured shock.`
- **Limit:** no performance score, automatic winner or assumption that quiet third-person openings are weak.

<a id="yt-script"></a>

### `yt-script` — write or revise the requested script

Use this to turn an idea, research notes or an approved outline into words that can be spoken. Specify whether you want clean narration, dialogue, an outline, separate production notes or just one section. The command can revise an existing draft while preserving approved material. Target runtime guides the writing, but an accurate finished duration depends on actual delivery, pauses and the edit.

- **Supply:** audience, topic/outline, format, target length, language, voice, truth mode and desired output boundary. Provide sources for factual material where possible.
- **Receive:** the requested outline, full script, clean narration, opening or revision. Runtime estimates disclose assumptions. Production notes can be separate.
- **Example:** `$yt-script Write a 6-minute English tutorial from this approved outline. Use plain spoken language and keep demonstration directions separate from narration.`
- **Scope example:** `$yt-script Rewrite only the first 80 words. Keep the rest unchanged.`
- **Limit:** a new channel needs no history. Fiction is allowed but must not become invented personal biography or factual evidence.

<a id="yt-package"></a>

### `yt-package` — pair titles with thumbnail concepts

Packaging means how the title and thumbnail present the video before someone watches. Together they need to communicate an understandable, appealing promise that the content fulfills. The command can propose thumbnail subjects, composition and text alongside title options, or explain weaknesses in an existing pairing. A title alone cannot establish whether the image is readable or whether the pair works at feed size.

- **Supply:** premise/outline/script, viewer, known constraints, current packaging or reference images.
- **Receive:** requested title/thumbnail concept pairs or an audit, explaining each pair's promise and fit with the actual video. Title-only requests remain title-only.
- **Example:** `$yt-package Give me three title/thumbnail pairs for this gardening tutorial. The thumbnails must work without a face. Recommend a pair and explain what the opening must deliver.`
- **Limit:** thumbnail briefs are text guidance; this package does not render images. Editorial scores are not predicted CTR.

<a id="yt-edit"></a>

### `yt-edit` — improve pacing and clarity

Use this after a draft exists, especially when points repeat, transitions are hard to follow or the pace does not suit the intended experience. Suggestions may include removing a repeated explanation, moving a reveal or making a sentence easier to say aloud. With timestamps it can identify intervals to review in an editor. Check those proposals against the actual performance and visuals before making cuts.

- **Supply:** script, transcript or timed captions; explain the intended tone and what should be preserved.
- **Receive:** proposed cuts/rewrites and pacing notes, using actual timing when present. Candidate cuts require review against the audio/visual edit.
- **Example:** `$yt-edit Tighten this narration while preserving its quiet pace and intentional pauses. Return a revised draft plus a short explanation of significant changes.`
- **Limit:** it does not alter media. A transcript gap alone does not prove dead air.

## Planning and supporting material

<a id="yt-plan"></a>

### `yt-plan` — make a feasible production plan

Use this to work out what can actually be completed with your resources. A plan can show which research must precede writing, what an illustrator or editor needs for a handoff, and how much work can fit before a target date. If your desired cadence exceeds your capacity, the response should explain the tradeoffs so you can adjust scope, schedule or resources.

- **Supply:** approved ideas, available hours/budget/team, cadence, dependencies, publishing goals and known dates.
- **Receive:** a workable plan/calendar, production dependencies and tradeoffs. Output cadence follows actual capacity rather than imposed quotas.
- **Example:** `$yt-plan Plan the next month for two documentary videos. I have six hours each week and no animator. Show research, writing and production handoff stages.`
- **Limit:** a calendar is guidance; it does not schedule uploads or create external tasks automatically.

<a id="yt-shorts"></a>

### `yt-shorts` — create standalone adaptations

A useful adaptation chooses a moment, explanation or mini-story that makes sense to someone who has never seen the longer piece. This command can identify candidates and rewrite the context, opening and ending for that smaller scope. A compelling excerpt may still need additional setup. For a completely new Short, `yt-ideas`, `yt-hooks` and `yt-script` also accept Shorts as the requested format.

- **Supply:** longer script/transcript/video and desired count, length, audience and production constraints.
- **Receive:** adaptation candidates with their own openings, context and payoffs; timing is measured only when suitable media/timestamps exist.
- **Example:** `$yt-shorts Find two self-contained Shorts in this tutorial transcript. Each needs a clear payoff without requiring viewers to watch the long video.`
- **Limit:** adapting wording/structure is not clipping/rendering a file. A Short should not be an unresolved teaser by default.

<a id="yt-seo"></a>

### `yt-seo` — draft search-facing text

SEO here means helping viewers and the platform understand the video's subject through accurate wording. Use this for descriptions, relevant terms and tags once the content is clear. Search tools can help investigate how people phrase a question when those tools are available. A video built around browsing or entertainment may need a different emphasis from a tutorial answering a specific query.

- **Supply:** actual video content, audience/language, description requirements, verified links and keyword evidence if available.
- **Receive:** accurate descriptions, relevant tags or search-oriented title angles as requested; pasteable text separate from uncertain research notes.
- **Example:** `$yt-seo Draft a concise description and relevant disambiguation tags for this balcony tomato tutorial. Use only these supplied resource links.`
- **Limit:** no ranking guarantee, fabricated search volume or keyword stuffing. It does not update live metadata.

<a id="yt-chapters"></a>

### `yt-chapters` — draft navigation labels

Chapters divide a video into named sections so viewers can find a useful part or understand its structure. Use actual section changes and labels that describe what happens there. For stories, you can ask the agent to avoid revealing a twist. With an untimed draft, work on the section names first and confirm timestamps after the narration or edit is available.

- **Supply:** timed transcript/audio-derived boundaries, or an untimed script with an explicit request for provisional sections.
- **Receive:** useful chapter labels and actual timestamps where justified; estimates are labelled. Check semantic boundaries and spoilers.
- **Example:** `$yt-chapters Turn this SRT into a pasteable chapter list. Avoid revealing the final answer in the labels and flag uncertain boundaries.`
- **Limit:** an untimed script cannot establish exact timestamps; structural checks do not guarantee platform display/eligibility.

<a id="yt-comment"></a>

### `yt-comment` — understand audience feedback

Use this when individual comments are difficult to turn into a clear decision. The response can group recurring questions, separate confusion from disagreement, and identify requests that could become future videos or clarifications. You can also request replies in the channel's voice. A handful of vocal commenters may not represent everyone watching, so the size and source of the sample matter.

- **Supply:** comment export, excerpts or accessible video references, plus the desired synthesis/reply task.
- **Receive:** themes, viewer questions, objections and useful angles; reply drafts when requested, with identities omitted where unnecessary.
- **Example:** `$yt-comment Group these anonymized comments into repeated questions and objections, then propose three video angles. Do not draft replies.`
- **Limit:** comments are a self-selected sample, not proof of the entire audience's sentiment. Replies are not posted.

## Performance and review

<a id="yt-retention"></a>

### `yt-retention` — interpret the retention curve

Retention describes how viewing continues across a video. This command examines where the supplied curve changes and relates those intervals to the opening, narration or edit when that material is available. For example, a decline during a transition can suggest several explanations to investigate. The next step should be a testable change supported by the evidence, rather than an automatic recommendation to rewrite everything.

- **Supply:** retention export/chart, video duration and available transcript/edit context. Declare units when ambiguous.
- **Receive:** measured changes and intervals, plausible explanations and a useful proposed experiment. Causes remain hypotheses without supporting evidence.
- **Example:** `$yt-retention Analyze this seconds/percent CSV with the timed transcript. The opening contains a long black frame; separate observations from explanations and suggest one test.`
- **Limit:** no universal healthy threshold and no assumption that the script caused every drop.

<a id="yt-analytics"></a>

### `yt-analytics` — interpret broader performance

Use this when the decision depends on how people discover, click and watch your content together. For example, a change in click-through rate means more when you know the traffic sources and how old the compared uploads are. The response can distinguish a distribution change from a possible packaging or viewing problem where the supplied evidence supports that distinction. It should identify what remains unresolved.

- **Supply:** authorized channel data/exports, date range, video age, format, traffic sources, relevant comparisons and the decision you face.
- **Receive:** observed performance, uncertainty, possible explanations and a measurable next experiment. Missing private data remains missing.
- **Example:** `$yt-analytics Compare these two long-form videos at seven days after publication. Account for traffic-source differences before recommending a packaging experiment.`
- **Difference:** retention focuses on viewing progression; analytics considers discovery, engagement, audience and other supplied metrics together.

<a id="yt-audit"></a>

### `yt-audit` — prioritize channel improvements

Use this when you need a broader view of what to work on next across several videos or the channel as a whole. The review connects the intended audience and promise with the actual topics, packaging, writing and available results. A useful audit ranks a manageable set of changes by evidence, likely relevance and feasibility, so you can act on the priorities without attempting every improvement at once.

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

## Terms used in the performance commands

| Term | Meaning here |
|---|---|
| Impressions | Recorded thumbnail displays counted by the platform; they do not cover every way someone can encounter a video |
| CTR (click-through rate) | The share of counted impressions that led to a view; interpret it alongside traffic source and comparison period |
| Retention curve | Viewing behavior across the video's timeline; changes identify intervals to investigate, not their causes by themselves |
| Traffic source | Where views came from, such as search, recommendations or external links; different sources can bring different audiences |
| Experiment | A proposed change with an outcome to observe, such as testing a clearer opening against a suitable baseline; a recommendation is not evidence the change worked |

If you do not have these metrics, say what evidence you do have. A transcript review or packaging critique can still be useful, but it should not be presented as a measured performance diagnosis.
