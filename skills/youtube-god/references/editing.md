# Edit guidance from transcripts and inspected media

## /yt-edit
Give an edit decision proposal, not an edited media file. Use measured transcript timings, the user's target and the selected format. A plain script can receive structural edits but not invented timecodes. Use available transcription tools for authorized sources if needed, or request a transcript.

Review repetitions, confusing detours, redundant exposition and genuine dead space. Preserve breaths, visual demonstrations, musical transitions, emotional silence, humor and necessary context. A repeated sentence can be a deliberate motif rather than a retake. If only a transcript is available, explain that visual-only sections and delivery cannot be judged.

`python <skills>/yt-edit/deadair.py transcript.srt --preserve-pauses --language en --json`
Supports SRT, VTT and Whisper-style JSON (`segments` object or segment list). Without `--preserve-pauses`, long gaps are candidates for review, not automatic cuts. `--floor` is a chosen detection threshold, not a quality rule. Filler matching is English-only; declare the content language. Overlapping candidates are counted once in potential removal totals.

The helper's runtime is the final transcript cue's end, not confirmed video duration. Its output contains candidate intervals and a hypothetical result only if all were accepted. Do not call that time removed, approved cuts, a final EDL or a verified shorter video until the user/editor has made and inspected the edit.

Return a concise proposed cut/rewrite table with actual time/quoted text, purpose, reason and any continuity risk. For narrative work, a strong revision may remove an entire redundant beat rather than accelerate every sentence. Honor an explicit request to tighten without changing the ending, voice or factual meaning.
