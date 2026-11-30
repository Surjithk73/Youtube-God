# Codex, Claude Code and Antigravity

This package uses standard `SKILL.md` folders and relative reference links. Task skills are entry points into the same YouTube God core, not independent systems. Keep the whole `skills/` bundle together: the wrappers and six helpers have sibling references. No external skill or specific MCP server is required.

## Invocation
| Host | Entry | Task example |
|---|---|---|
| Claude Code | `/youtube-god` | `/yt-script ...` when installed as local skills; plugin installations may namespace commands |
| Codex | `$youtube-god` or select the skill | `$yt-script ...`; `/skills` is the host's skill picker, not our custom task |
| Antigravity | Skill mention or available skill command | Select/mention `yt-script`; native slash exposure depends on the surface/version |
| Other compatible agents | Read `youtube-god/SKILL.md` | Ask it to route `youtube-god script ...` |

For a consistent slash-style request on any host, invoke the master skill and include `/yt-script ...` in the message. The master treats that as a route; it does not register or emulate a host UI dropdown. If the host intercepts an unsupported slash command, use the native skill mention instead. Never claim slash-menu registration was verified without inspecting that app.

## Files and tools
Resolve links from the loaded skill's folder, not a hard-coded home directory. Resolve helper scripts to absolute paths before invoking them. Use the interpreter actually available (`python`, `python3`, or another verified Python 3.10+ entry); quote file paths for the active shell. No helper needs network or third-party Python packages. If execution is unavailable, perform the editorial work without claiming the script ran.

Discover search/YouTube/analytics tools from the host's tool list. Connector names, schemas, sign-in, available models and permissions differ. Use available capabilities rather than hard-coding one vendor's tool calls. A plain chatbot can read the same guidance but may require the user to provide web extracts/files. Copying a skill does not sync account connections, channel profiles or chat memory.

## Installation
Run the package's `tools/install.py --help`. Project-local Codex/Antigravity installations use `.agents/skills`; Claude uses `.claude/skills`. The installer copies all sibling skills, refuses existing destinations and does not edit global configuration. Use `--profiles` only when initializing the bundled channel workspace. It refuses an existing channel index rather than replacing it.

The package includes optional `agents/openai.yaml` UI labels. Other hosts can ignore them. Invocation and installation documentation should be checked against the host's current official documentation when troubleshooting changes:
- https://learn.chatgpt.com/docs/build-skills
- https://code.claude.com/docs/en/skills
- https://antigravity.google/docs/skills

The guidance is portable; equivalent results, native command menus and tool availability are not guaranteed across models or apps. Validation reports must distinguish structural/local tests, behavioral simulations and actual host UI tests.
