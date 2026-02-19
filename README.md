# Telegram Bot with Python + Gemini Flash API

## 1) Create and activate virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 2) Install dependencies

```bash
pip install -r requirements.txt
```

## 3) Configure environment variables

```bash
cp .env.example .env
```

Then open `.env` and set:

- `TELEGRAM_BOT_TOKEN`: from BotFather on Telegram
- `GEMINI_API_KEY`: from Google AI Studio
- `GEMINI_MODEL`: default is `gemini-2.0-flash`

## 4) Run bot

```bash
python bot.py
```

## Bot behavior

- `/start`: welcome message
- `/help`: command list
- Any normal message: sends prompt to Gemini Flash and returns response

## Notes

- This starter uses long polling (easy local run).
- If Telegram message is too long, you may need chunking logic for very large responses.

## Deploy to Render

### Option A: Blueprint (recommended)

This repo includes `render.yaml`, so Render can create the service automatically.

1. Push this project to GitHub.
2. In Render, click **New +** -> **Blueprint**.
3. Connect your GitHub repo and select this repository.
4. Render will detect `render.yaml` and propose a worker service.
5. Set secret env vars in Render:
   - `TELEGRAM_BOT_TOKEN`
   - `GEMINI_API_KEY`
6. Click **Apply**.

### Option B: Manual setup

1. In Render, click **New +** -> **Background Worker**.
2. Connect your GitHub repo.
3. Configure:
   - Environment: `Python`
   - Build command: `pip install -r requirements.txt`
   - Start command: `python bot.py`
4. Add env vars:
   - `TELEGRAM_BOT_TOKEN`
   - `GEMINI_API_KEY`
   - `GEMINI_MODEL=gemini-2.0-flash` (optional override)
5. Deploy.

### Important

- Use a **Background Worker**, not a Web Service, because this bot uses long polling.
- Free plans may sleep or restart; paid plans are more reliable for always-on bots.
# bot-api-sombath
