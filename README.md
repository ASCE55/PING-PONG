# 🏓 Discord Ping-Pong Bot

A simple Python Discord bot that responds with **`pong 🏓`** whenever anyone says `ping` or `!ping` in a Discord channel.

---

## 🚀 Setup Instructions

### 1. Create a Discord Bot & Get Your Token
1. Go to the [Discord Developer Portal](https://discord.com/developers/applications).
2. Click **New Application** (top right) and give it a name.
3. Go to the **Bot** tab on the left menu:
   - Click **Add Bot** or reset/copy your **Token**.
   - Under **Privileged Gateway Intents**, enable **MESSAGE CONTENT INTENT** (Toggle it ON and save changes).
4. Go to **OAuth2 -> URL Generator**:
   - Under **Scopes**, select `bot`.
   - Under **Bot Permissions**, select `Send Messages` and `Read Message History`.
   - Copy the generated URL at the bottom, paste it into your browser, and invite the bot to your Discord server.

---

## ⚙️ Project Configuration

1. Open the [.env](file:///c:/Users/mugil/OneDrive/Desktop/test%20bot%20git/.env) file in this directory.
2. Replace `YOUR_BOT_TOKEN_HERE` with your actual Discord Bot Token:
   ```env
   DISCORD_TOKEN=your_copied_bot_token_here
   ```

---

## 🏃 Running the Bot

Run the bot with Python:

```bash
python bot.py
```

Once running, you will see:
```text
----------------------------------------
Logged in as: YourBotName (ID: 1234567890)
Status: Bot is online and listening for ping commands!
----------------------------------------
```

Now, type **`ping`** or **`!ping`** in any Discord channel your bot has access to, and it will reply:

> **user**: ping  
> **bot**: pong 🏓
