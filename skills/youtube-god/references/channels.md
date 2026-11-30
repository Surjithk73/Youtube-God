# Channel selection and voice

## Profile location
The user may point to a channel folder or profile file. Otherwise look for `channels/index.json` in the current workspace or a user-designated shared workspace. Read only the selected profile. The distribution's `channels/` index starts empty, with no active channel. Examples outside the installed skills are illustrative, not current channel preferences. With no accessible profile, use the current request and ask only for task-critical unknowns.

Channel resolution: explicit channel/profile in this request, then an unambiguous channel in the current conversation, then the index's `active_channel`. If multiple channels remain plausible, ask which one before channel-specific research, persistence or analytics. Do not switch the index based on a guess. Relative profile paths are relative to the index file's folder. Use workspace-relative asset/source paths for portability, not one user's home directory.

Use [profile-template.json](../assets/profile-template.json) when creating a profile. Record unconfirmed fields as null or an explicitly provisional proposal. Ask about audience, format, content language, goals and capacity only when needed for the task; do not demand a complete questionnaire. Keep channels independent. Propose visual identity as guidance, not generated media. Store approved changes only when the request authorizes setup/update; preserve other fields.

## /yt-channel
Create, select, inspect or update a channel profile. Return its identity and confirmed/provisional fields. If file writes are authorized, inspect existing data, update only the intended channel, and report the actual saved path. If file access is absent, deliver a portable profile block for the user to retain. Loading a skill alone does not change the active channel.

## /yt-voice
Build the narrator/presenter voice from the user's actual writing, voice notes, transcripts or explicit preferences. A new channel can use a provisional voice without any history. For future refinement, distinguish how the creator talks from how their narrator should sound. Researching competitors does not authorize cloning their identity.

Analyze register, sentence lengths/rhythm, point of view, emotional range, recurring vocabulary, favored openings/endings, humor, avoided claims and examples of what feels wrong. Ground an inferred trait in a supplied example; a preference can come directly from the user. Capture spoken versus written differences and the content language. Write compact guidance and a short sample when requested. Do not label a handful of examples a validated personality assessment.

Store approved voice guidance in the channel profile's `voice` object or a channel-local file it explicitly references. Do not maintain a second conflicting global voice file. Personal stories need the user's real beats; fictional narrator style needs no invented claim about the creator's life.

Do not infer a niche, audience, voice or production style from a bundled example. A new channel starts with its own approved preferences. Faceless storytelling is one supported format, not a package-wide default.
