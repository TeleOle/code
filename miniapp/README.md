# Telegram Mini App

A complete Telegram Mini App template with Flask backend and responsive frontend.

## Features

- ✅ Telegram WebApp integration
- ✅ User authentication via Telegram
- ✅ Responsive design with Telegram theme colors
- ✅ Haptic feedback support
- ✅ Secure data validation
- ✅ RESTful API endpoints
- ✅ Ready for deployment

## Project Structure

```
miniapp/
├── app.py                 # Flask backend server
├── bot.py                 # Telegram bot with inline keyboard & menu button
├── requirements.txt       # Python dependencies
├── README.md             # This file
└── static/
    └── index.html        # Frontend HTML/CSS/JS
```

## Setup Instructions

### 1. Create a Telegram Bot

1. Open Telegram and search for `@BotFather`
2. Send `/newbot` command
3. Follow the instructions to create your bot
4. Copy the bot token (you'll need it later)

### 2. Configure Environment Variables

Set your bot token as an environment variable:

```bash
export TELEGRAM_BOT_TOKEN="your_bot_token_here"
```

Or create a `.env` file:

```
TELEGRAM_BOT_TOKEN=your_bot_token_here
PORT=5000
```

### 3. Install Dependencies

```bash
cd miniapp
pip install -r requirements.txt
```

### 4. Run the Application

**Start the Flask backend:**
```bash
python app.py
```

The app will start on `http://localhost:5000` (or the port specified in PORT env var).

**Configure the bot menu button (one-time setup):**
```bash
python bot.py --setup
```

**Start the Telegram bot:**
```bash
python bot.py
```

You can run both commands in separate terminals, or use a process manager like `supervisor` or `systemd` in production.

### 5. Deploy Your App

Deploy to a hosting service that supports HTTPS (required by Telegram):

**Popular options:**
- Railway
- Render
- Heroku
- Vercel (with serverless functions)
- AWS/GCP/Azure

### 6. Configure Telegram Mini App

**Option A: Menu Button (Recommended)**

The menu button is already configured when you run `python bot.py --setup`. Users can click the menu button next to the chat input to launch the Mini App.

**Option B: Inline Keyboard Button**

When users send `/start` to your bot, they'll see an inline keyboard with a "🎮 Launch Mini App" button that opens the Mini App directly.

**Option C: Direct Link**

Share this link with users:
```
https://t.me/your_bot_username?startapp=miniapp
```

Or configure in BotFather manually:
1. Open `@BotFather` in Telegram
2. Send `/mybots` and select your bot
3. Go to `Bot Settings` → `Menu Button` → `Configure Menu Button`
4. Send the URL of your deployed app (must be HTTPS)
5. Give it a title

## API Endpoints

### POST /api/init
Initialize the Mini App with user data.

### POST /api/action
Handle user actions (click_button, save_data, etc.)

### GET/POST /api/user-data
Get or update user-specific data.

## Frontend Features

- **User Info Display**: Shows Telegram user information
- **Stats Grid**: Display score, level, and coins
- **Interactive Buttons**: With haptic feedback
- **Theme Integration**: Automatically uses Telegram's color scheme
- **Responsive Design**: Works on all device sizes

## Customization

### Change Colors

The app automatically adapts to Telegram's theme. To customize:

```css
/* In static/index.html */
:root {
    --tg-theme-bg-color: #ffffff;
    --tg-theme-text-color: #000000;
    --tg-theme-button-color: #3390ec;
    --tg-theme-button-text-color: #ffffff;
}
```

### Add New Actions

In `app.py`, add new action handlers:

```python
if action == 'your_action':
    # Your logic here
    return jsonify({'success': True, 'message': 'Success!'})
```

In `index.html`, call the API:

```javascript
async function yourFunction() {
    const response = await fetch('/api/action', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({
            action: 'your_action',
            user: JSON.stringify(user),
            initData: tg.initData
        })
    });
}
```

## Security Notes

- Always validate `initData` from Telegram (implemented in `validate_telegram_data()`)
- Use HTTPS in production (required by Telegram)
- Never expose your bot token in frontend code
- Store sensitive data in environment variables

## Testing Locally

For local testing with Telegram:

1. Use ngrok to expose your local server:
   ```bash
   ngrok http 5000
   ```

2. Use the ngrok HTTPS URL in BotFather

## Troubleshooting

**App doesn't load:**
- Check that your URL is HTTPS
- Verify bot token is correct
- Check browser console for errors

**Validation fails:**
- Ensure bot token matches the one from BotFather
- Check that initData is being sent correctly

**Theme colors not working:**
- Make sure you're opening in Telegram, not a regular browser
- Check that Telegram WebApp script is loaded

## License

MIT License - Feel free to use and modify!
