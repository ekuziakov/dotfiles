# Dotfiles

A keyboard-first macOS setup for development and everyday work.

## Philosophy

- **Keyboard-first.** Switch workspaces, move windows, and navigate projects without reaching for the mouse.
- **Declarative.** Keep packages, configuration, and macOS defaults in Git; keep credentials on the machine.
- **Deliberate.** Prefer open-source tools and keep the core setup small enough to understand and maintain.

## Stack

| Role | Tools |
| --- | --- |
| Window management | [AeroSpace](https://github.com/nikitabobko/AeroSpace) |
| Key remapping | [Karabiner-Elements](https://karabiner-elements.pqrs.org/) |
| Terminal | [Ghostty](https://ghostty.org/), [Herdr](https://herdr.dev/) |
| Shell and prompt | [Fish](https://fishshell.com/), [Starship](https://starship.rs/) |
| Editors | [Zed](https://zed.dev/), [Neovim](https://neovim.io/) |
| Git | [Lazygit](https://github.com/jesseduffield/lazygit) |
| Coding agents | [OpenCode](https://opencode.ai/), [Codex](https://github.com/openai/codex) |
| Browser | [Zen](https://zen-browser.app/) |
| Packages and runtimes | [Homebrew](https://brew.sh/), [mise](https://mise.jdx.dev/) |
| Configuration links | [Dotbot](https://github.com/anishathalye/dotbot) |

See [`configs/Brewfile`](configs/Brewfile) for the full package and application list.

## Installation

The full bundle targets Apple Silicon Macs. Install [Homebrew](https://brew.sh/)
and make sure `brew`, `git`, and `python3` are on your `PATH`. Install Fish before
running the bootstrap: the installer calls it before it runs the Homebrew bundle.

> [!WARNING]
> The installer runs `brew bundle --force-cleanup`. Homebrew packages and apps
> that aren't in the Brewfile may be removed. Review the bundle before running
> it on a machine you already use.

If you already have a `~/.aerospace.toml`, back it up and move it aside before
installing. Dotbot won't overwrite it.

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

## AeroSpace shortcuts

Open AeroSpace after installation; this configuration doesn't start it at login.

| Shortcut | Action |
| --- | --- |
| `⌥` + `H` / `J` / `K` / `L` | Focus the window to the left / below / above / right |
| `⌥⇧` + `H` / `J` / `K` / `L` | Move the focused window |
| `⌥` + `1`–`9` | Switch workspaces |
| `⌥⇧` + `1`–`9` | Send the focused window to another workspace |
| `⌥` + `Tab` | Return to the previous workspace |
| `⌥` + `F` | Toggle fullscreen |

See the [AeroSpace configuration](configs/aerospace/aerospace.toml) for all bindings.

## Repository layout

```text
.
├── configs/           # App configuration and Brewfile
├── platforms/mac/     # macOS defaults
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

For Hindsight in OpenCode, put the full MCP endpoint in `hindsight-url` and the
raw token in `hindsight-token`, both without quotes or a trailing newline. Don't
include `Bearer` in the token file; OpenCode adds it. If you don't use Hindsight,
set `"disabled": true` for that server in
[`configs/opencode/opencode.jsonc`](configs/opencode/opencode.jsonc).
