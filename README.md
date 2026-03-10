# YouTube RSS Watcher

Monitor YouTube channels via RSS feeds and get notified on Discord when new videos drop. Filters out Shorts automatically.

## Features

- Watch multiple YouTube channels simultaneously
- Post new video notifications to a Discord webhook
- Automatically filter out YouTube Shorts
- Track last seen video per channel to avoid duplicates
- Lightweight — only two dependencies (`feedparser`, `requests`)

## How to get a YouTube channel RSS feed URL

YouTube provides an RSS feed for every channel. To get it:

1. Go to the YouTube channel page
2. View the page source or inspect the page (`Ctrl+U` or `Cmd+U`)
3. Search for `channel_id` — you'll find something like:

   ```
   https://www.youtube.com/channel/UCxxxxxxxxxxxxxxxxxxxxxx
   ```

4. Take the channel ID (the part starting with `UC...`) and plug it into this URL:

   ```
   https://www.youtube.com/feeds/videos.xml?channel_id=YOUR_CHANNEL_ID
   ```

**Alternative — quick method:**

1. Open the YouTube channel in your browser
2. Look at the URL — if it shows `/channel/UCxxxxx`, the ID is right there
3. If the URL shows `/@username` instead, open the page source and search for `externalId` or `channel_id` to find the actual ID

**Example:**

```
Channel: ThePrimeTime
ID:      UCUyeluBRhGPCW4rPe_UvBZQ
RSS URL: https://www.youtube.com/feeds/videos.xml?channel_id=UCUyeluBRhGPCW4rPe_UvBZQ
```

## Setup

```bash
# Clone the repo
git clone <repo-url>
cd youtube-rss-watcher

# Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -e ".[dev]"
```

## Configuration

### 1. Add YouTube channels

Edit `src/youtube_rss_watcher/config.json`:

```json
[
    {
        "name": "ThePrimeTime",
        "url": "https://www.youtube.com/feeds/videos.xml?channel_id=UCUyeluBRhGPCW4rPe_UvBZQ"
    },
    {
        "name": "Fireship",
        "url": "https://www.youtube.com/feeds/videos.xml?channel_id=UCsBjURrPoezykLs9EqgamOA"
    }
]
```

### 2. Set your Discord webhook URL

In `src/youtube_rss_watcher/main.py`, replace the `DISCORD_WEBHOOK_URL` value with your actual webhook URL:

```python
DISCORD_WEBHOOK_URL = "https://discord.com/api/webhooks/your/webhook/url"
```

To create a Discord webhook: **Server Settings → Integrations → Webhooks → New Webhook**.

## Usage

```bash
python -m youtube_rss_watcher.main
```

The watcher reads the configured channels, fetches their RSS feeds, compares against the last known video (stored in `state.json`), and sends any new videos to Discord.

## How it works

```
config.json          RSS Feed            Discord
┌──────────┐    ┌───────────────┐    ┌───────────┐
│ Channels │───>│ feedparser    │───>│ Webhook   │
│ to watch │    │ (skip Shorts) │    │ POST      │
└──────────┘    └───────┬───────┘    └───────────┘
                        │
                  ┌─────▼─────┐
                  │ state.json│
                  │ (tracker) │
                  └───────────┘
```

## Development

```bash
# Run tests
pytest

# Lint
ruff check .
```

## Tech Stack

- **Python** >= 3.11
- **feedparser** — RSS feed parsing
- **requests** — HTTP requests to Discord webhook

## License

MIT — see [LICENSE](LICENSE).
