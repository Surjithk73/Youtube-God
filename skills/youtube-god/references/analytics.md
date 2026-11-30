# Analytics, retention and channel audits

## Evidence before diagnosis
Confirm the intended channel/video, format, publication age, date range, sample size and traffic source. Use relevant available connected analytics tools; use exports/screenshots when private access is unavailable. Do not demand a paid connector. Do not compare a fresh Short to a mature long video or a search-heavy video to a browse-heavy one without explaining the difference.

## /yt-analytics
Start with the user's decision: appeal, reach, engagement, satisfaction, conversion, revenue or sustainability. Interpret impressions and CTR together with traffic source and sample size; interpret average view duration/percentage with length, audience and retention shape. Look for returning-viewer and goal-relevant outcomes where data exists. Public competitors' views do not reveal their private metrics.

Explain what changed, how large the observed change is and which alternative explanations remain. Low views can reflect limited impressions, packaging mismatch, audience fit, content, distribution age or other factors. No metric alone proves the cause. Do not infer that a video is 'fine' and packaging must be the problem from a smooth retention curve. A small sample may justify waiting or gathering data.

Recommend a practical next experiment with a hypothesis, proposed change, metric, comparison group/window and stopping/readout condition. Prefer a change that isolates the suspected issue; acknowledge that observational before/after comparisons can be confounded. No fixed universal CTR, 30-second loss or upload-frequency benchmark. Compare relevant own-channel baselines where available; otherwise label the benchmark unknown.

## /yt-retention
Inspect the curve and its units before interpreting. A curve can be sampled/coarse, partial or above 100% due to rewatching. Identify opening behavior, decline intervals, flat stretches and rewatches. Cross-reference the actual words, visuals, sound and topic changes. Distinguish measured intervals from exact exit instants and plausible causes from proof.

An early decline can involve the title/opening mismatch, script, editing, audio, visual readability or wrong audience. A middle decline does not automatically mean cut the script. Quiet reflection can be intended. If black frames/loud audio coincide with a dip, prioritize inspecting that evidence without claiming correlation proves cause. Recommend the next test appropriate to the available data.

Optional helper:
`python <skills>/yt-retention/retention.py retention.csv --duration 420 --axis percent --values percent --transcript narration.srt --json`
Headers such as `seconds,retention_percent` or `elapsedVideoTimeRatio,audienceWatchRatio` can identify units. Unknown units require explicit flags; percent/ratio position axes require actual video duration. The helper interpolates within provided points, never across missing opening spans, and reports no causal/healthy verdict. Extra unsupported export formats should be inspected and deliberately normalized, not guessed into numeric columns.

## /yt-audit
Use the user's goal to choose the audit scope. Inspect recent and representative videos, visible channel positioning, actual packaging/openings, production capacity and available analytics. State sample/access limitations. A repeated title syntax, irregular cadence or low view count is not automatically a diagnosed defect.

Return prioritized findings with evidence, expected benefit and cost; identify what works only when actually observed. Highlight the highest-value next action while honoring a requested detailed audit. Do not manufacture three compliments or suppress important findings to meet a 'one fix' template. Verify rights/accuracy issues where they affect the plan. No automatic live changes.
