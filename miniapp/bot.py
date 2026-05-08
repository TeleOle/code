#!/usr/bin/env python3
"""
Telegram Bot Script for Mini App Integration
Handles /start command with inline keyboard button (web_app type)
and configures the menu button to launch the Mini App
"""

import os
import requests
from flask import Flask, request, jsonify
import json

# Configuration
BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN', '8432220753:AAG9vPoDs-Nmih1dYErjNKve1jYKEcsG_uw')
WEB_APP_URL = os.getenv('WEB_APP_URL', 'https://your-deployed-url.com')  # Replace with your deployed URL

# Telegram Bot API endpoints
BASE_URL = f'https://api.telegram.org/bot{BOT_TOKEN}'

app = Flask(__name__)


def set_webhook(webhook_url):
    """Set webhook for receiving updates."""
    url = f'{BASE_URL}/setWebhook'
    data = {
        'url': webhook_url,
        'allowed_updates': ['message', 'callback_query']
    }
    response = requests.post(url, json=data)
    return response.json()


def delete_webhook():
    """Delete webhook (use polling instead)."""
    url = f'{BASE_URL}/deleteWebhook'
    response = requests.post(url)
    return response.json()


def get_updates(offset=None):
    """Get updates from Telegram."""
    url = f'{BASE_URL}/getUpdates'
    params = {'offset': offset, 'timeout': 30} if offset else {'timeout': 30}
    response = requests.get(url, params=params, timeout=35)
    return response.json()


def send_message(chat_id, text, reply_markup=None, parse_mode='HTML'):
    """Send a message to a chat."""
    url = f'{BASE_URL}/sendMessage'
    data = {
        'chat_id': chat_id,
        'text': text,
        'parse_mode': parse_mode
    }
    if reply_markup:
        data['reply_markup'] = json.dumps(reply_markup)
    
    response = requests.post(url, json=data)
    return response.json()


def answer_callback_query(callback_query_id, text=None, show_alert=False):
    """Answer a callback query."""
    url = f'{BASE_URL}/answerCallbackQuery'
    data = {
        'callback_query_id': callback_query_id,
        'show_alert': show_alert
    }
    if text:
        data['text'] = text
    
    response = requests.post(url, json=data)
    return response.json()


def set_chat_menu_button(button_type='web_app', web_app_url=None):
    """
    Set the menu button for the bot.
    button_type: 'default', 'commands', or 'web_app'
    """
    url = f'{BASE_URL}/setChatMenuButton'
    
    if button_type == 'web_app' and web_app_url:
        data = {
            'menu_button': {
                'type': 'web_app',
                'text': '🚀 Open Mini App',
                'web_app': {
                    'url': web_app_url
                }
            }
        }
    else:
        data = {
            'menu_button': {
                'type': button_type
            }
        }
    
    response = requests.post(url, json=data)
    return response.json()


def handle_start_command(chat_id, username=None):
    """Handle /start command with inline keyboard containing web_app button."""
    
    # Create inline keyboard with web_app type button
    keyboard = {
        'inline_keyboard': [
            [
                {
                    'text': '🎮 Launch Mini App',
                    'web_app': {
                        'url': WEB_APP_URL
                    }
                }
            ],
            [
                {
                    'text': 'ℹ️ About',
                    'callback_data': 'about'
                },
                {
                    'text': '📞 Support',
                    'callback_data': 'support'
                }
            ]
        ]
    }
    
    welcome_text = f"""
<b>👋 Welcome to the Mini App Bot!</b>

Hello{f', @{username}' if username else ''}! 

Click the button below to launch our amazing Mini App right inside Telegram:

✨ <b>Features:</b>
• Seamless integration with Telegram
• Real-time data synchronization
• Beautiful responsive UI
• Haptic feedback support

Tap <b>"🎮 Launch Mini App"</b> to get started!
    """
    
    return send_message(chat_id, welcome_text.strip(), reply_markup=keyboard)


def handle_callback_query(callback_query):
    """Handle callback queries from inline buttons."""
    callback_data = callback_query.get('data', '')
    chat_id = callback_query['message']['chat']['id']
    callback_query_id = callback_query['id']
    
    if callback_data == 'about':
        text = """
<b>ℹ️ About This Bot</b>

This bot demonstrates Telegram Mini Apps integration with:
• Inline keyboard buttons (web_app type)
• Menu button configuration
• Secure authentication
• Responsive UI design

Built with Flask + Telegram WebApp API
        """
        answer_callback_query(callback_query_id, show_alert=True)
        send_message(chat_id, text.strip())
    
    elif callback_data == 'support':
        text = """
<b>📞 Support</b>

Need help? Contact us:
• Email: support@example.com
• Telegram: @support_username

We're here to help 24/7!
        """
        answer_callback_query(callback_query_id, show_alert=True)
        send_message(chat_id, text.strip())
    
    else:
        answer_callback_query(callback_query_id, text='Unknown action')


@app.route('/webhook', methods=['POST'])
def webhook_handler():
    """Handle incoming webhook updates."""
    update = request.get_json()
    
    if 'message' in update:
        message = update['message']
        chat_id = message['chat']['id']
        username = message.get('from', {}).get('username')
        
        # Handle /start command
        if message.get('text') == '/start':
            handle_start_command(chat_id, username)
    
    elif 'callback_query' in update:
        callback_query = update['callback_query']
        handle_callback_query(callback_query)
    
    return jsonify({'status': 'ok'}), 200


def run_polling():
    """Run the bot using long polling."""
    print(f"🤖 Bot started with token: {BOT_TOKEN[:20]}...")
    print(f"🌐 Web App URL: {WEB_APP_URL}")
    print("⏳ Listening for messages...")
    
    offset = None
    
    while True:
        try:
            result = get_updates(offset)
            
            if result.get('ok'):
                updates = result.get('result', [])
                
                for update in updates:
                    offset = update['update_id'] + 1
                    
                    if 'message' in update:
                        message = update['message']
                        chat_id = message['chat']['id']
                        username = message.get('from', {}).get('username')
                        
                        # Handle /start command
                        if message.get('text') == '/start':
                            print(f"📩 Received /start from @{username or 'unknown'}")
                            handle_start_command(chat_id, username)
                    
                    elif 'callback_query' in update:
                        callback_query = update['callback_query']
                        print(f"🔘 Callback: {callback_query.get('data')}")
                        handle_callback_query(callback_query)
        
        except KeyboardInterrupt:
            print("\n🛑 Bot stopped by user")
            break
        except Exception as e:
            print(f"❌ Error: {e}")
            import time
            time.sleep(5)


if __name__ == '__main__':
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == '--setup':
        # Setup mode: Configure menu button
        print("🔧 Setting up bot...")
        
        # Set menu button
        result = set_chat_menu_button('web_app', WEB_APP_URL)
        if result.get('ok'):
            print("✅ Menu button configured successfully!")
        else:
            print(f"❌ Failed to set menu button: {result}")
        
        # Optionally set webhook (uncomment if using webhook)
        # webhook_result = set_webhook('https://your-domain.com/webhook')
        # print(f"Webhook setup: {webhook_result}")
        
        print("\n📝 Next steps:")
        print("1. Run the bot: python bot.py")
        print("2. Send /start to your bot in Telegram")
        print("3. Click the inline button or menu button to launch Mini App")
        
    elif len(sys.argv) > 1 and sys.argv[1] == '--webhook':
        # Run with webhook
        webhook_url = os.getenv('WEBHOOK_URL', 'https://your-domain.com/webhook')
        set_webhook(webhook_url)
        print(f"✅ Webhook set to: {webhook_url}")
        app.run(host='0.0.0.0', port=int(os.getenv('PORT', 5000)))
    
    else:
        # Default: Run with polling
        run_polling()
