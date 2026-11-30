# Channel profiles

Profiles let the same skills support multiple niches without mixing their audiences, voice or production limits. They are optional for one-off requests. The public `channels/index.json` has `active_channel: null` and no channels.

## Recommended setup

Install into a separate working folder using `--profiles`. Open that workspace in your AI app, then ask `yt-channel` to create and save a profile with your confirmed preferences. Unknown fields should stay `null` or explicitly provisional.

```text
$yt-channel Create and save a channel profile with ID cooking-basics.
Audience: adults learning to cook for themselves.
Language: English. Format: practical on-camera tutorials, 6–8 minutes.
Capacity: two videos per month. Goal: make basic techniques feel achievable.
Select it as the active channel. Leave voice and visual identity unconfirmed.
```

The profile concerns your project; this does not create an account on YouTube. Use the equivalent skill syntax for your host. A request that authorizes only analysis should receive proposed changes without saving them.

## File structure

```text
my-workspace/
  .agents/skills/...
  .claude/skills/...
  channels/
    index.json
    cooking-basics/profile.json
    history-stories/profile.json
```

Example index:

```json
{
  "schema_version": 1,
  "active_channel": "cooking-basics",
  "channels": {
    "cooking-basics": "cooking-basics/profile.json",
    "history-stories": "history-stories/profile.json"
  }
}
```

Profile paths are relative to the folder containing the index. The complete field template is [profile-template.json](../skills/youtube-god/assets/profile-template.json). It includes niche, audience, language, formats, duration, truth mode, goals, capacity, voice, visual identity, references and confirmed/unresolved preferences.

For manual setup, copy the template into `channels/<your-id>/profile.json`, set its ID and known preferences, then register its relative path in the index. Preserve valid JSON; `null` means unknown, not permission for the model to invent a preference.

## Selecting and updating

An explicit channel/profile in your request takes priority, followed by unambiguous conversation context, then the index's active channel. If several channels are plausible, the agent should ask before channel-specific research or saved updates.

```text
$yt-channel Select cooking-basics as the active channel in this workspace.
$yt-channel Inspect the selected profile and list unresolved fields.
$yt-voice Propose a warmer narrator voice for cooking-basics; do not save yet.
```

Your current request can override a profile preference for one task without rewriting the saved preference. New channels should inherit no other channel's niche or voice automatically.

## Examples and privacy

[The faceless-storytelling profile](../examples/channels/faceless-storytelling/profile.json) is an illustrative example. It is not automatically installed or selected. If it suits you, copy it into your private workspace, customize it and explicitly register/select it. Its sample values are not confirmed preferences.

Keep real profiles, analytics, transcripts and account configuration in your private workspace. Repository `.gitignore` rules reduce accidental commits of local installations and profile subfolders, but do not make arbitrary files private. The root index is tracked as a blank scaffold: changing it in the public source checkout can still appear in a commit. Do not store credentials in a profile. Skill updates should preserve your workspace's `channels/` folder.
