#!/usr/bin/env python3
"""
𝗥𝗘𝗗-𝗫 𝗩𝗜𝗣 𝗕𝗢𝗧 - 𝗖𝗢𝗡𝗙𝗜𝗚𝗨𝗥𝗔𝗧𝗜𝗢𝗡 𝗙𝗜𝗟𝗘
✅ All Configuration Settings in One File
"""

import requests
import socket

# ===================================================================
# 𝗕𝗢𝗧 𝗖𝗢𝗡𝗙𝗜𝗚𝗨𝗥𝗔𝗧𝗜𝗢𝗡
# ===================================================================

# 🔐 Bot Token
BOT_TOKEN = "8506906525:AAEVk7T1DA31_jXNYKbH7g56cQnLI3Fstek"

# 👑 Admin ID
ADMIN_CHAT_ID = "8342612082"

# 📢 Telegram Channels
CHANNEL_1 = "https://t.me/REDX64"
CHANNEL_2 = "https://t.me/+mLJdbk_6_uw0ZDNl"
CHANNEL_3 = "https://t.me/REDX_64"

# 🖼️ Welcome Image
WELCOME_IMAGE = "https://i.supaimg.com/abce83ee-6c82-4218-b7cc-9f0e1d465ce5.jpg"

# 👨‍💻 Developer Info
DEVELOPER_NAME = "𝗥𝗘𝗗𝗫_64"
DEVELOPER_USERNAME = "@REDX_64"

# 🌐 Web Host Configuration
# If using Railway/Heroku/VPS, set this to your domain
WEB_HOST = "redx-phishing.onrender.com"  # Change to your host
PORT = 5000

# ===================================================================
# 𝗦𝗘𝗥𝗩𝗘𝗥 𝗜𝗣 𝗗𝗘𝗧𝗘𝗖𝗧𝗜𝗢𝗡
# ===================================================================

def get_server_ip():
    """
    Auto-detect server IP for local/VPS deployment
    For Railway/Heroku, use WEB_HOST directly
    """
    try:
        # If WEB_HOST is set, use it (for Railway/Heroku)
        if WEB_HOST and WEB_HOST != "localhost":
            return WEB_HOST
            
        # For local/VPS, detect IP
        response = requests.get('https://api.ipify.org?format=json', timeout=5)
        if response.status_code == 200:
            return response.json()['ip']
    except:
        try:
            # Try local IP
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            local_ip = s.getsockname()[0]
            s.close()
            return local_ip
        except:
            try:
                # Try ngrok
                ngrok_resp = requests.get('http://localhost:4040/api/tunnels', timeout=3)
                if ngrok_resp.status_code == 200:
                    tunnels = ngrok_resp.json()['tunnels']
                    if tunnels:
                        return tunnels[0]['public_url'].replace('https://', '').replace('http://', '').split(':')[0]
            except:
                return "localhost"

SERVER_IP = get_server_ip()

# ===================================================================
# 𝗗𝗔𝗧𝗔𝗕𝗔𝗦𝗘 𝗖𝗢𝗡𝗙𝗜𝗚
# ===================================================================

DB_NAME = 'redx_vip.db'

# ===================================================================
# 𝗣𝗛𝗜𝗦𝗛𝗜𝗡𝗚 𝗣𝗔𝗚𝗘𝗦 𝗖𝗢𝗡𝗙𝗜𝗚
# ===================================================================

PLATFORM_CONFIGS = {
    'instagram': {
        'title': "Instagram • Free Followers",
        'site_name': "Instagram",
        'placeholder1': "Instagram Username",
        'placeholder2': "Password",
        'icon': "📱",
        'redirect_url': "https://instagram.com"
    },
    'facebook': {
        'title': "Facebook - Log In",
        'site_name': "Facebook",
        'placeholder1': "Email or phone number",
        'placeholder2': "Password",
        'icon': "🔵",
        'redirect_url': "https://facebook.com"
    },
    'freefire': {
        'title': "Free Fire - Free Diamonds",
        'site_name': "Free Fire",
        'placeholder1': "Player ID",
        'placeholder2': "Password",
        'icon': "🎮",
        'redirect_url': "https://ff.garena.com"
    },
    'gmail': {
        'title': "Gmail",
        'site_name': "Gmail",
        'placeholder1': "Email",
        'placeholder2': "Password",
        'icon': "📧",
        'redirect_url': "https://gmail.com"
    },
    'paypal': {
        'title': "PayPal",
        'site_name': "PayPal",
        'placeholder1': "Email",
        'placeholder2': "Password",
        'icon': "💳",
        'redirect_url': "https://paypal.com"
    },
    'spotify': {
        'title': "Spotify",
        'site_name': "Spotify",
        'placeholder1': "Email",
        'placeholder2': "Password",
        'icon': "🎵",
        'redirect_url': "https://spotify.com"
    },
    'twitter': {
        'title': "Twitter",
        'site_name': "Twitter",
        'placeholder1': "Email",
        'placeholder2': "Password",
        'icon': "🐦",
        'redirect_url': "https://twitter.com"
    },
    'netflix': {
        'title': "Netflix",
        'site_name': "Netflix",
        'placeholder1': "Email",
        'placeholder2': "Password",
        'icon': "📺",
        'redirect_url': "https://netflix.com"
    }
}

PLATFORM_NAMES = {
    'instagram': 'Instagram Free Followers',
    'facebook': 'Facebook Login',
    'freefire': 'Free Fire Diamonds',
    'gmail': 'Gmail Login',
    'paypal': 'PayPal Money',
    'spotify': 'Spotify Premium',
    'twitter': 'Twitter Blue',
    'netflix': 'Netflix Premium'
}

print(f"✅ Config loaded: Server IP = {SERVER_IP}, Port = {PORT}")