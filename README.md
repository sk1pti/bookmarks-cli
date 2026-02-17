# Bookmarks CLI

Manage browser bookmarks from terminal.

## Features

- 📚 Add/list/search bookmarks
- 🏷️ Tag-based organization
- 🔗 Open URLs in browser
- 📤 Import from browser
- 🌙 Simple JSON storage

## Usage

```bash
# Add bookmark
bookmark add "https://github.com" --title "GitHub" --tag "dev"

# List bookmarks
bookmark list
bookmark list --tag dev

# Search
bookmark search "python"

# Open in browser
bookmark open 3

# Import Chrome bookmarks
bookmark import ~/Library/Application\ Support/Google/Chrome/Default/Bookmarks

# Export
bookmark export bookmarks.json
```

## Install

```bash
pip install bookmarks-cli
```

## License

MIT
