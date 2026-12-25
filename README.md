# Dotfiles

A keyboard-first macOS setup for development and everyday work.

## Philosophy

- **Keyboard-first.** Navigate tools and projects without reaching for the mouse.
- **Declarative.** Keep packages, configuration, and macOS defaults in Git; keep credentials on the machine.
- **Deliberate.** Prefer open-source tools and keep the core setup small enough to understand and maintain.

## Daily tools

| Tool | How I use it |
| --- | --- |
| Bitwarden | Store credentials and use its SSH agent for key-based access. |
| FlClash | Run the local HTTP proxy for every Fish session. Tools that honor `HTTP_PROXY` and `HTTPS_PROXY` use `http://127.0.0.1:7897`. |
| Maccy | Find and reuse recent clipboard entries. |
| Rex | Use as my terminal and manage coding-agent sessions, including from my phone. |
| Handy | Dictate text into any app with the right Command key. |
| Parrot | Read selected text aloud. |
| Zen | Browse the web. |
| Nimbra | Read and archive email with keyboard shortcuts. |
| Zed and Neovim | Use Zed for coding. The repo also configures Neovim for terminal editing. |
| Obsidian | Open Markdown repositories as vaults and browse their notes. |
| Fish and Starship | Use Fish as my shell and Starship for the prompt. |
| Codex | Use as my coding agent in Rex. |
| OrbStack and Lazygit | Run Docker locally and work with Git from the terminal. |
| Homebrew, mise, and Dotbot | Install packages and apps with Homebrew, manage development tools with mise, and link configuration with Dotbot. |

See [the Brewfile](configs/Brewfile) for the full package and app list.

## Installation

The full bundle targets Apple Silicon Macs. Install [Homebrew](https://brew.sh/)
and make sure `brew`, `git`, and `python3` are on your `PATH`. Install Fish before
running the bootstrap: the installer calls it before it runs the Homebrew bundle.

> [!WARNING]
> The installer runs `brew bundle --force-cleanup`. Homebrew packages and apps
> that aren't in the Brewfile may be removed. Review the bundle before running
> it on a machine you already use.

```sh
brew install fish
git clone https://github.com/ekuziakov/dotfiles.git ~/.dotfiles
cd ~/.dotfiles
./install
```

The installer initializes Dotbot, symlinks configuration, prepares local secret
templates, installs the Brewfile and [mise tools](configs/mise/config.toml), and
applies [macOS defaults](platforms/mac/settings.fish) for Finder, the Dock,
Mission Control, and screenshots.

### Optional: Make Fish your login shell

Run this from your current macOS shell (zsh or Bash), then open a new terminal:

```sh
fish_path="$(command -v fish)"
grep -Fxq "$fish_path" /etc/shells || printf '%s\n' "$fish_path" | sudo tee -a /etc/shells
chsh -s "$fish_path"
```

## After installation

Dotbot links the Zed settings and keymap, Ghostty, Fish, and other tracked configuration. Review [the install configuration](install.conf.yaml) to see what the bootstrap restores. Finish the settings that require app access or a macOS prompt:

- **Bitwarden.** Sign in to the desktop app, enable its SSH agent, and run `ssh-add -l` from Fish with the vault unlocked to check that it offers your keys. [Bitwarden SSH agent setup](https://bitwarden.com/help/ssh-agent/)
- **FlClash.** Import the profile from its original source and start the local proxy. Confirm that it listens on the address in the table above. Keep subscriptions and profile exports containing credentials out of Git.
- **Handy.** Grant Microphone and Accessibility access, set the dictation shortcut to right Command, select a speech model, and dictate a test sentence into another app. [Handy first-launch setup](https://handy.computer/docs)
- **Maccy.** Set your clipboard shortcut and launch preference if you use custom settings. Grant Accessibility access if you enable automatic paste. [Maccy setup notes](https://github.com/p0deje/Maccy#faq)
- **Rex.** Reconnect the phone client to the Rex server on the new Mac and check that you can open and control a test terminal. [Rex](https://www.superlogical.com/rex)
- **Nimbra.** Connect your mail accounts and check that each inbox syncs. Review the [initial preferences](#nimbra).
- **Zen and coding tools.** Reconnect browser sync if you use it and confirm that the data you care about came across. Sign in to the coding agents you use and restore any required integration credentials using the instructions below. [Zen sync help](https://docs.zen-browser.app/faq)

The installer links [global Codex instructions](configs/codex/AGENTS.md) into `~/.codex/AGENTS.md` and each [shared skill](skills/) into its own directory under `~/.agents/skills/`. It also links the [Codex hooks](configs/codex/hooks.json) for Rex and Impeccable. Review new or changed hooks with `/hooks` in Codex.

Alongside [Rex](skills/rex/SKILL.md) and [Impeccable](skills/impeccable/SKILL.md), four skills run only when named in a Codex prompt.

- [`$independent-review`](skills/independent-review/SKILL.md) asks a fresh agent to check work against the original objective.
- [`$task-planning`](skills/task-planning/SKILL.md) divides an objective into verifiable deliverables.
- [`$handoff`](skills/handoff/SKILL.md) prepares a concise document for the next session.
- [`$challenge-assumptions`](skills/challenge-assumptions/SKILL.md) tests the reasoning behind a proposed decision.

### Nimbra

On macOS, Dotbot copies the [initial preferences](configs/nimbra/settings.json)
to `~/Library/Application Support/Nimbra/settings.json` only when that file is
missing. The template enables anonymous usage counts, remote images, business
logos and website icons. Change these in Nimbra on an existing Mac.

Nimbra replaces the file when saving and adds account details, signatures and
recent searches. Keep the live file local. To carry a change to future installs,
edit the corresponding preference in the template.

### Codex in T3 Code

Dotbot links [T3 Code settings](configs/t3-code/settings.json) to
`~/.t3/userdata/settings.json`. Codex uses the local FlClash proxy. Review changes
made in T3 Code for private values before committing.

### Browser Use in Codex

The bootstrap installs the pinned Browser Use CLI with mise and registers its
bundled skill under `~/.codex/skills/browser-use/`. On an existing machine,
run these commands to apply just the Browser Use setup:

```sh
mise install pipx:browser-use
mise exec -- browser-use skill install --target codex
```

Open `chrome://inspect/#remote-debugging` in Chrome and enable **Allow remote
debugging for this browser instance**. On macOS, if the terminal running Codex
cannot read Chrome's `DevToolsActivePort` file, allow **Google Chrome** for that
terminal app under **System Settings → Privacy & Security → Files & Folders**.
For Codex running in Rex, grant the permission to **Rex**.

In a fresh Codex session, ask Browser Use to open `https://example.com` and read
its heading. Click **Allow** if Chrome asks to approve the connection. The
connection can access the browser session's tabs and signed-in sites. Local
Browser Use works without a Chrome extension or a Browser Use Cloud account.

If Browser Use has already fallen back to a temporary Chromium profile, run
`mise exec -- browser-use --reload` after granting access. Run
`mise exec -- browser-use --doctor` if the connection still fails.

### Hindsight

For a Hindsight MCP connection, the installer also links a [Codex authentication helper](configs/codex/hindsight-headers.py). It reads the raw bearer token from the owner-only file `~/.config/secrets/hindsight-token`. Keep the bank URL and MCP settings in the private repo that owns the service.

## Repository layout

```text
.
├── configs/           # App configuration and Brewfile
├── platforms/mac/     # macOS defaults
├── skills/            # Codex skills
├── scripts/           # Setup helpers
├── secrets.example/   # Empty secret templates
├── dotbot/            # Dotbot submodule
├── install            # Bootstrap entry point
└── install.conf.yaml  # Symlinks and setup tasks
```

## Maintenance

Edit [`configs/`](configs) for application settings and
[`install.conf.yaml`](install.conf.yaml) for symlinks and setup tasks. Changes
to files that are already symlinked don't need a reinstall. When the package
list or setup tasks change, preview the cleanup before re-running the installer:

```sh
brew bundle cleanup --file "$HOME/.dotfiles/configs/Brewfile"
```

Decline the cleanup prompt to preview without removing anything. If the list
looks right, run `~/.dotfiles/install` to apply the changes.

## Secrets

The installer creates missing files in `~/.config/secrets/` from empty
[`secrets.example/`](secrets.example) templates. The directory is set to mode
`700` and new files to `600`; existing files are never overwritten. Fill the
files from your password manager and keep the values out of Git.

To prepare the files without installing anything else:

```sh
bash ~/.dotfiles/scripts/setup-secrets.sh
```
