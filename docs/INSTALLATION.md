# Installation and troubleshooting

## What you are installing

YouTube God is a bundle of Markdown skills, shared references, optional Python helpers and optional UI metadata. It is not an executable video editor or a hosted service. Your AI app reads the instructions and uses its own available tools.

Use **two folders**: the downloaded repository for source/updates, and a separate workspace for actual channels and project files. This keeps personal profiles and exports out of a public source checkout.

## Automatic project-local installation

Download and extract the GitHub ZIP, or clone the repository. Open a terminal at the folder containing `README.md`, `skills/` and `tools/`. Python 3.10+ is needed; no third-party packages are required.

```sh
python tools/install.py --project "../my-channel-workspace" --host all --profiles --dry-run
python tools/install.py --project "../my-channel-workspace" --host all --profiles
```

Replace the path with your chosen workspace. Paths containing spaces must remain quoted. On some systems use `python3`; on Windows `py -3` may be available. A successful install reports its actual destinations.

| Option | Effect |
|---|---|
| `--project PATH` | Required target workspace; creates it if needed |
| `--host codex` | Copies all skills into `PATH/.agents/skills/` (default) |
| `--host antigravity` | Uses the same `PATH/.agents/skills/` location |
| `--host claude` | Copies all skills into `PATH/.claude/skills/` |
| `--host all` | Installs both locations |
| `--profiles` | Initializes `PATH/channels/index.json` with no active channel; refuses an existing `channels/` directory |
| `--dry-run` | Validates and lists destinations without creating them |

The installer refuses existing destination skill folders before copying. It does not change global settings, sign in, install plugins or connect accounts. Do not target a folder inside one of the source skill folders. Do not use `--profiles` for a workspace already containing channels.

Then open the **target workspace** in the intended AI app. If skills were added during a conversation and do not appear, start a new conversation or refresh the app's skill discovery. Menus differ by app/version; inspect discovery rather than assuming that copying files registered a slash menu.

## Invocation by app

| App | Typical invocation | Notes |
|---|---|---|
| Codex | `$youtube-god`, `$yt-script`, or select a skill | `/skills` is a host picker, not one of this package's task commands |
| Claude Code | `/youtube-god`, `/yt-script` | Applies to local skill installation; plugin namespaces can differ |
| Antigravity | Select/mention the relevant skill | Native slash exposure depends on the surface/version and remains untested here |
| Other compatible agents | Ask the agent to read `skills/youtube-god/SKILL.md` | File, tool and execution capabilities determine what it can actually do |

Master routing works after the master has been loaded: `youtube-god hooks ...`, or a message containing `/yt-hooks ...`. If the host intercepts an unsupported slash command, use the native skill mention or natural-language route instead.

Official host references: [Codex skills](https://learn.chatgpt.com/docs/build-skills), [Claude Code skills](https://code.claude.com/docs/en/skills), [Antigravity skills](https://antigravity.google/docs/skills). Consult the host's current documentation when troubleshooting discovery changes. This package does not promise identical behavior across models.

## Manual installation without Python

Copy **every child folder of this repository's `skills/` directory** into the target host location:

```text
your-workspace/.agents/skills/youtube-god/SKILL.md
your-workspace/.agents/skills/yt-script/SKILL.md
your-workspace/.agents/skills/yt-hooks/SKILL.md
...all remaining yt-* folders...
```

For Claude Code, use `.claude/skills/` instead. Do not create `skills/skills/` or copy only `SKILL.md`: relative references, helpers, assets and licences must travel together. Preserve unrelated installed skills and compare any existing YouTube God installation before replacing files.

Optionally copy the empty `channels/` scaffold into the workspace if it has no channels yet. See [channel profiles](CHANNELS.md). Python helpers remain unavailable until a suitable interpreter is installed; ordinary drafting can still work.

## Another computer or a ZIP

Transfer the source ZIP, extract it, and run the same installer into that computer's chosen workspace. Copy your private `channels/` folder separately if you want the same channel settings. Connections, credentials, chat history and plugin subscriptions do not transfer with this repository.

A ZIP attachment in an ordinary chat is not the same as a skill installation. Claude's website and other chat products may require a different import structure; this multi-skill repository is not certified as their upload format.

## Updates and removal

Installed skills are copies. `git pull` in the source checkout does **not** update `.agents/skills` or `.claude/skills` in another workspace. Review the source changes, back up local modifications, then deliberately replace only the package's 21 skill folders in each host location. The installer does not provide an overwrite switch or automatic merge.

Do not replace the workspace's `channels/` during a skill update. For removal, remove only this package's master and 20 task folders from the applicable installation location. Leave other skills and private channel/project data intact. A disposable clean workspace is useful for testing updates before replacing your working installation.

## Common problems

| Symptom | Check |
|---|---|
| Skill does not appear | Correct workspace is open; hidden installation directory exists; `SKILL.md` is one level under `skills/`; refresh discovery |
| Master loads but task references fail | Entire sibling bundle was copied; relative layout was preserved |
| Installer refuses an existing destination | Existing install or channel folder is present; compare it instead of forcing overwrite |
| `python` is not found | Try a verified `python3`/`py -3` command, or manually copy the skills |
| No live metrics or transcripts | The host may lack the relevant tool/account access; provide a file or excerpt |
| Wrong niche or voice | Select the intended channel and inspect its profile; examples should not be active automatically |
| Analytics helper rejects a CSV | Declare units and check headers/duration; see [helper formats](HELPERS.md) |

For a bug report include the host/version, Python version if relevant, invoked command, expected result, actual result and a minimal anonymized input. Never include credentials or private analytics unless you intend to disclose them publicly.
