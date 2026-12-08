# Working on dotfiles

Start with [README.md](README.md) for workstation workflows and installation. Keep this repository usable on its own. Put private infrastructure details and personal operational notes in personal-system.

- Edit the source in [configs/](configs/) for app and shell settings. Use the [Brewfile](configs/Brewfile) for packages and apps, [mise](configs/mise/config.toml) for development tools, and [install.conf.yaml](install.conf.yaml) for symlinks and setup steps. Update the README when installation or daily usage changes.
- Keep reusable agent instructions and skills here where they are shared across projects. Keep project-specific instructions with their project. Preserve unrelated local changes and review generated app state before tracking it.
- Track stable, portable app settings in their native format when the app supports it. Document manual setup in the README when it depends on a login, device pairing, or macOS permission. Keep personal data and app state in the appropriate backup.
- Keep credentials in Bitwarden and use local secret files when required by an app. Commit empty templates and references only.
- Verify changes with the narrowest available check, such as shell syntax checks or a test with a temporary home directory. The installer can remove Homebrew packages, clean up symlinks, and apply macOS defaults. Review those effects before running it on a live workstation.
