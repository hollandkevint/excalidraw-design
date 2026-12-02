# Install

`excalidraw-design` is an Agent Skill. The canonical skill directory is
`skills/excalidraw-design/`; the host manifests in this repository point at
that same directory. The renderer is Python standard library code. It does not
need `pip`, npm, a network connection, or a global install at runtime.

## Requirements

- Python 3.10 or later for the bundled validator and renderer.
- A Chromium or Chrome executable only when PNG output is required. Set
  `CHROMIUM=/full/path/to/chromium` or pass `--chromium /full/path/to/chrome`.
- No browser is needed for `.excalidraw`, `.svg`, or `.html` output. On a host
  without Chromium, pass `--no-png` and use the SVG or scene JSON.

The renderer command is:

```bash
python3 skills/excalidraw-design/scripts/diagram.py \
  render INPUT.json --out-dir OUT
```

With a browser this writes `INPUT.excalidraw`, `INPUT.svg`, `INPUT.html`, and
`INPUT.png`. With `--no-png`, it writes the first three files only.

## Plain skill with `npx skills`

The [Vercel `skills` CLI](https://github.com/vercel-labs/skills) discovers the
skill under this repository's `skills/` directory. Install it for one host:

```bash
npx skills add hollandkevint/excalidraw-design \
  --skill excalidraw-design -a claude-code -g -y
npx skills add hollandkevint/excalidraw-design \
  --skill excalidraw-design -a codex -g -y
```

Use `-a cursor`, `-a opencode`, or another supported agent as needed. Omit
`-g` for a project-local install, or use `--all` to choose all discovered
agents interactively. The CLI may create symlinks or copies depending on the
choice you make; it does not register a Claude, Codex, or Gemini plugin.

Check the local skill install with:

```bash
npx skills list
```

`npx skills add` is a local install operation. A successful command is not
evidence that a host session has loaded the skill; start a new session or use
the host's reload command and ask it to list its skills.

## Claude Code plugin

This repository includes `.claude-plugin/plugin.json` and a marketplace entry.
For a public GitHub checkout, add the marketplace and install the plugin from a
shell:

```bash
claude plugin marketplace add hollandkevint/excalidraw-design
claude plugin install excalidraw-design@excalidraw-design --scope user
```

Use `--scope project` to enable it for a repository, or `--scope local` for
the current checkout only. In an interactive Claude Code session, the
equivalent one-step form is available in current releases:

```text
/plugin install excalidraw-design --marketplace hollandkevint/excalidraw-design
```

On older releases, use two steps in the session:

```text
/plugin marketplace add hollandkevint/excalidraw-design
/plugin install excalidraw-design@excalidraw-design
```

Verify registration from the shell with `claude plugin list`, or open
`/plugin` and check the Installed tab. A session that was open during install
may need `/reload-plugins`. The [Claude Code plugin documentation](https://code.claude.com/docs/en/plugins/install)
defines the scopes and the version requirements for the one-step forms.

For a local checkout while developing, load the plugin for one session with
`claude --plugin-dir .`. This is a local smoke check, not a marketplace
registration.

## Codex plugin

The repository has the current portable `plugin.json`, the compatible
`.codex-plugin/plugin.json`, and a repo marketplace at
`.agents/plugins/marketplace.json`. From a checked-out copy:

```bash
codex plugin marketplace add .
codex plugin add excalidraw-design@excalidraw-design
codex plugin marketplace list
codex plugin list
```

The same marketplace can be added from GitHub after this repository is
available there:

```bash
codex plugin marketplace add hollandkevint/excalidraw-design
codex plugin add excalidraw-design@excalidraw-design
codex plugin marketplace list
codex plugin list
```

The local marketplace entry is named `excalidraw-design`; enable it in a
trusted project's `.codex/config.toml` when the client requires an explicit
project setting:

```toml
[plugins."excalidraw-design@excalidraw-design"]
enabled = true
```

Restart the Codex desktop app or start a new Codex session after installing.
`codex plugin marketplace list` proves the marketplace is registered;
`codex plugin list` proves the plugin is installed; a skill appearing in a
later session proves that the plugin was loaded. For a plain skill install,
use the `npx skills add ... -a codex` command above instead.

The repository marketplace follows the current OpenAI plugin layout: the
manifest is at the plugin root, skills are under `skills/`, and
`.codex-plugin/plugin.json` remains as a compatibility overlay. See the
[OpenAI plugin packaging guide](https://developers.openai.com/plugins/build/plugins)
for the portable layout and local marketplace rules.

## Gemini CLI extension

`gemini-extension.json` is at the repository root. Gemini CLI discovers the
skill bundled under `skills/` automatically; the manifest does not need a
second skill-path field.

Install from GitHub:

```bash
gemini extensions install \
  https://github.com/hollandkevint/excalidraw-design --consent
```

For a local checkout, run this from the repository root:

```bash
gemini extensions install . --consent
```

For iterative development, `gemini extensions link .` avoids copying the
checkout. Verify with `gemini extensions list`, then restart Gemini CLI and run
`/skills list` (or `/skills reload` in a session) to confirm discovery. An
extension install copies the source; use `gemini extensions update
excalidraw-design` after a source change. See the [Gemini extension reference](https://github.com/google-gemini/gemini-cli/blob/main/docs/extensions/reference.md)
for install, link, update, and skill-discovery behavior.

## Claude.ai custom skill ZIP

Download the [Claude.ai ZIP](https://github.com/hollandkevint/excalidraw-design/releases/latest/download/excalidraw-design-claude-skill.zip) or build it from this checkout. The ZIP contains the skill directory at its root.

```bash
python3 package/build_claude_skill_zip.py --check
python3 package/build_claude_skill_zip.py
```

The output is `dist/excalidraw-design-claude-skill.zip` with this shape:

```text
excalidraw-design/
  SKILL.md
  LICENSE
  references/
  scripts/
  profiles/
```

Open Claude → **Customize → Skills** → **+** → **Create skill** → **Upload a
skill**, then select the ZIP and enable it. The helper intentionally excludes
repository manifests, docs, tests, caches, and `__pycache__`; all files needed
by `SKILL.md` remain inside the skill folder. The [Claude custom skills guide](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)
documents the required folder-at-root ZIP layout.

Claude's hosted code sandbox may not include Chromium. On that surface, ask
for SVG, HTML, or the editable `.excalidraw` scene and omit PNG. If the host
does provide Chromium, pass its executable path through `CHROMIUM` or
`--chromium`; no Python browser package is required.

Uploading and enabling the ZIP is a live Claude account action. Running
`--check` or building the archive locally only proves the package shape and
does not upload or enable anything.

## Manual editable install

For contributors who want updates from a clone, link the inner skill directory
to one host's discovery root:

```bash
ln -s "$(pwd)/skills/excalidraw-design" \
  "$HOME/.claude/skills/excalidraw-design"
```

Use `$HOME/.agents/skills/excalidraw-design` for Codex or
`$HOME/.gemini/skills/excalidraw-design` for Gemini instead. Create the parent
directory first and choose one discovery root per host so the same skill is
not loaded twice.

## Remove or update

| Install | Update | Remove |
|---|---|---|
| Claude Code plugin | `claude plugin update excalidraw-design@excalidraw-design` | `claude plugin uninstall excalidraw-design@excalidraw-design` |
| `npx skills` | `npx skills add hollandkevint/excalidraw-design --skill excalidraw-design` | `npx skills remove excalidraw-design` (add `-g` for global) |
| Codex marketplace | `codex plugin marketplace upgrade excalidraw-design` | `codex plugin marketplace remove excalidraw-design` |
| Gemini extension | `gemini extensions update excalidraw-design` | `gemini extensions uninstall excalidraw-design` |
| Claude.ai ZIP | Build and upload a new ZIP | Disable/delete it in **Customize → Skills** |
| Editable link | `git pull` in the clone | Remove the link, not the clone |

## Verification status

The package checks in this repository are intentionally split:

1. **Local smoke:** parse manifests, run `package/build_claude_skill_zip.py
   --check`, run `python3 .../diagram.py types`, and render with `--no-png`.
2. **Live registration:** run the host-specific install command, then verify
   with `claude plugin list`, `codex plugin marketplace list`, `gemini
   extensions list`, `npx skills list`, or the Claude.ai Skills UI.

No command in this repository silently installs globally, uploads a ZIP,
publishes a marketplace, or edits a user's canvas.
