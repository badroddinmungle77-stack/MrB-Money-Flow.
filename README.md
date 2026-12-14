# MrB Money Flow starter

DEMO ONLY: sample stock prices, volume ratios, turnover, RSI and flow scores are illustrative, not live data or trading signals.

## Deploy
Upload all files and the `templates` folder to a private GitHub repository. Create a Render Web Service connected to that repository. Build command: `pip install -r requirements.txt`. Start command: `gunicorn app:app`.

Set these environment variables in the hosting provider's private Environment/Secrets settings:
- `MRB_APP_PASSWORD`: strong private dashboard password
- `TELEGRAM_BOT_TOKEN`: Telegram bot token (optional until bot setup)
- `TELEGRAM_CHAT_ID`: Telegram chat ID (optional until bot setup)

Never commit tokens, passwords, or API secrets to GitHub. Free hosting may sleep and is not suitable for guaranteed market-hour alerts. Use an always-on service before relying on alerts.

Before live market use, obtain an authorized Indian market-data feed and confirm rights for API use, storage, display and redistribution. No broker order placement is implemented.
