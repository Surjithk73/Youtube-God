# Research, plugin tools and evidence

## Available capabilities first
Inspect the host's exposed tool/connector inventory or discovery mechanism. Choose the relevant available capability: web search/extraction; public YouTube metadata/transcripts/comments; connected channel analytics; local CSV/SRT/JSON inspection. For example, an available vidIQ connector may provide discovery, keywords and authorized channel metrics. A web/search plugin may provide primary sources. These are capability examples, not hard-coded dependencies or a request to install another skill.

Use relevant available tools proactively within the requested scope. Do not duplicate a successful read with several providers merely to appear thorough. Use targeted searches, follow promising primary sources and check timestamps. If the provider requires its own instructions, follow the host's requirements; this package does not supply those tools or bypass their rules. Do not claim a tool was used when it was not.

## Research method
1. Define audience question, format, territory/language and time window from context; ask only if their absence changes the result.
2. Gather a bounded useful sample. State how channels/videos were chosen, how many were inspectable and whether the sample is biased toward hits. Compare typical videos and misses where possible, not only the most-viewed page.
3. Inspect the actual evidence: titles and thumbnails for packaging; timed transcripts for writing; frames/video for visuals and editing; comments for audience requests; owner exports for CTR/retention/revenue. A thumbnail screenshot cannot establish cutting speed or voice performance. A transcript cannot show camera movement or exact vocal delivery.
4. Separate what repeats from why it might help. Note counterexamples, missing modalities and alternate explanations. Turn promising observations into an original feasible test.
5. Deliver the decision, linked supporting examples, retrieval/window information and material gaps. Save a source ledger with claim, URL/file, date, scope and confidence if producing a reusable research artifact.

## Metrics discipline
Keep actual measurements, provider estimates, calculations and editorial judgments in separate columns. Name geography, query, collection date, units and provider methodology when available. Keyword search volume does not equal browse demand. Subscriber ratios, view velocity and title formulas do not establish a causal mechanism. A large public view count does not reveal profits.

CTR, impressions, retention and revenue of competitors are usually not public. Report unavailable data rather than infer it from views. Monetization potential depends on audience, region, format, rights, advertiser demand and monetization route; propose revenue models before guessing CPM. Verify current policy and eligibility claims against YouTube's official sources when they affect a decision. No account-warming rituals, universal upload quotas or guaranteed viral outcomes.

## Missing access
With no live tools, analyze the supplied sources and label conclusions provisional. Ask for the smallest essential missing artifact (a URL, transcript, thumbnail image, comments sample or analytics export). Do not require private account access when a file suffices. A blocked page is an access gap, not evidence that its content says nothing. Do not claim exhaustive coverage or exact market size from a partial sample.

## Outlier helper
`python <skills>/yt-viral/swipe.py videos.json --min 2 --json`
Input: a list or `{ "videos": [...] }` with `channel`, `title`, `views`, optional `url`, explicit `format`, and user-defined comparable `age_bucket`. Missing views are excluded. Known formats and supplied age buckets are compared separately; at least four usable observations are required per group. Four is a minimal heuristic, not a representative sample guarantee. Unknown ages remain a reported limitation. Build groups from typical comparable uploads; never imply that hand-picked winners represent the whole channel. Multiples are descriptive, not forecasts.
