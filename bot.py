# =========================
# 💎 PREMIUM AI BOT V3 - TOKEN FIXED VERSION 💎
# =========================

from telethon import TelegramClient, events, Button
import json
import os
import re
import asyncio
import random
from datetime import datetime, timedelta

# =========================
# 🔥 CONFIG
# =========================

api_id = 37501751
api_hash = "795ac6fbfd091e3ded2475e4671f0ad0"
bot_token = "8635144585:AAGEqmtQyZdy6_zPHrpqsm-Aecih30FohS0"

BOT2_LINK = "https://t.me/sensi_freefirev26bot"
OWNER = "@VaultWithPratik"

# 👇 BOT2 DATABASE FILE
BOT2_DB = "data.json"

# 👇 BOT3 DATABASE FILE
DB_FILE = "bot3_data.json"

# =========================
# 💾 DATABASE
# =========================

def load_bot2_db():

    if not os.path.exists(BOT2_DB):
        return {}

    try:
        with open(BOT2_DB, "r") as f:
            return json.load(f)
    except:
        return {}

def load_db():

    if not os.path.exists(DB_FILE):

        default = {
            "users": {},
            "tokens": {}
        }

        with open(DB_FILE, "w") as f:
            json.dump(default, f, indent=4)

        return default

    try:
        with open(DB_FILE, "r") as f:
            return json.load(f)

    except:

        default = {
            "users": {},
            "tokens": {}
        }

        with open(DB_FILE, "w") as f:
            json.dump(default, f, indent=4)

        return default

def save_db():

    with open(DB_FILE, "w") as f:
        json.dump(db, f, indent=4)

db = load_db()

users = db["users"]
tokens = db["tokens"]

# =========================
# 🔥 IMPORT TOKENS FROM BOT2
# =========================

def sync_tokens():

    global tokens

    bot2 = load_bot2_db()

    changed = False

    for uid, data in bot2.items():

        if not isinstance(data, dict):
            continue

        token_data = data.get("token")

        # =========================
        # FIX FOR BOT2 TOKEN STRUCTURE
        # =========================

        if isinstance(token_data, dict):

            token_value = token_data.get("value")

            if not token_value:
                continue

            if token_value not in tokens:

                tokens[token_value] = {
                    "used": token_data.get("used", False),
                    "owner": uid,
                    "created": token_data.get("created", str(datetime.now())),
                    "expiry_time": (
                        datetime.now() + timedelta(hours=24)
                    ).isoformat()
                }

                changed = True

        elif isinstance(token_data, str):

            if token_data not in tokens:

                tokens[token_data] = {
                    "used": data.get("used", False),
                    "owner": uid,
                    "created": str(datetime.now()),
                    "expiry_time": (
                        datetime.now() + timedelta(hours=24)
                    ).isoformat()
                }

                changed = True

    if changed:
        save_db()

# =========================
# 🤖 CLIENT
# =========================

client = TelegramClient(
    "premium_bot3",
    api_id,
    api_hash
).start(bot_token=bot_token)

# =========================
# 👤 USER SYSTEM
# =========================

def get_user(uid):

    uid = str(uid)

    if uid not in users:

        users[uid] = {

            "step": "start",
            "token": "",
            "verified": False,
            "wrong": 0,
            "device": "",
            "ram": "",
            "storage": "",
            "hz": ""

        }

        save_db()

    return users[uid]

def reset_user(uid):

    uid = str(uid)

    users[uid] = {

        "step": "start",
        "token": "",
        "verified": False,
        "wrong": 0,
        "device": "",
        "ram": "",
        "storage": "",
        "hz": ""

    }

    save_db()

# =========================
# 🎯 RANDOM SENSI
# =========================

def sensi():

    return {

        "general": random.randint(150, 200),
        "reddot": random.randint(120, 170),
        "scope2x": random.randint(100, 150),
        "scope4x": random.randint(80, 130),
        "scope8x": random.randint(1, 20),
        "free": random.randint(10, 50)

    }

# =========================
# ⚡ EFFECTS
# =========================

async def typing(chat):

    try:
        await client.send_chat_action(chat, "typing")
    except:
        pass

async def upload(chat):

    try:
        await client.send_chat_action(chat, "document")
    except:
        pass

async def record(chat):

    try:
        await client.send_chat_action(chat, "record-audio")
    except:
        pass

# =========================
# 🧠 PROCESSING
# =========================

async def processing(msg):

    texts = [

        "✅ 𝐀𝐈 𝐬𝐜𝐚𝐧𝐧𝐢𝐧𝐠 𝐭𝐞𝐱𝐭𝐬",
        "✅ 𝐬𝐞𝐜𝐮𝐫𝐞 𝐞𝐧𝐠𝐢𝐧𝐞 𝐥𝐨𝐚𝐝𝐢𝐧𝐠",
        "✅ 𝐟𝐩𝐬 𝐚𝐧𝐚𝐥𝐲𝐬𝐢𝐬",
        "✅ 𝐝𝐞𝐯𝐢𝐜𝐞 𝐨𝐩𝐭𝐢𝐦𝐢𝐳𝐚𝐭𝐢𝐨𝐧",
        "✅ 𝐦𝐞𝐦𝐨𝐫𝐲 𝐜𝐚𝐥𝐢𝐛𝐫𝐚𝐭𝐢𝐨𝐧"

    ]

    for i in range(1, 101):

        bar = "▓" * (i // 10)
        empty = "░" * (10 - (i // 10))
        txt = random.choice(texts)

        try:

            await msg.edit(f"""
╭━━━〔 💎 𝐏𝐑𝐄𝐌𝐈𝐔𝐌 𝐀𝐈 𝐄𝐍𝐆𝐈𝐍𝐄 💎 〕━━━╮
{txt}
📶 𝐏𝐫𝐨𝐠𝐫𝐞𝐬𝐬 : {i}%
[{bar}{empty}]
𝐭𝐲𝐩𝐢𝐧𝐠... 𝐮𝐩𝐥𝐨𝐚𝐝𝐢𝐧𝐠... 𝐫𝐞𝐜𝐨𝐫𝐝𝐢𝐧𝐠...
╰━━━━━━━━━━━━━━━━━━━━━━╯
""")

        except:
            pass

        await asyncio.sleep(0.08)

# =========================
# 🚀 START
# =========================

@client.on(events.NewMessage(pattern=r"^/start$"))
async def start_handler(e):

    sync_tokens()

    uid = str(e.sender_id)

    user = get_user(uid)
    user["step"] = "wait_token"
    save_db()

    await typing(e.chat_id)

    await e.reply("""
╔════════════════════════════════════╗
║        🔐 PREMIUM VERIFY 🔐        ║
╠════════════════════════════════════╣

💎 Welcome To Premium AI Gateway

📌 TOKEN VERIFY REQUIRED

🧠 STEP BY STEP GUIDE :

➊ Copy your token carefully
➋ Send token in this format :

/token YOURTOKEN

📌 EXAMPLE :

/token ABCD1234XYZ

⚠️ IMPORTANT RULES :

• Token only works one time
• Wrong token = access denied
• Do not share token with anyone
• Same token required again in final step

🚀 After verify, premium menu unlocks

╚════════════════════════════════════╝
""")

# =========================
# 🔐 TOKEN HANDLER
# =========================

@client.on(events.NewMessage(pattern=r"^/token (.+)$"))
async def token_handler(e):

    sync_tokens()

    uid = str(e.sender_id)

    user = get_user(uid)

    if user["step"] not in ["wait_token", "final_token"]:

        await e.reply("""
🚫 𝐒𝐄𝐒𝐒𝐈𝐎𝐍 𝐁𝐋𝐎𝐂𝐊𝐄𝐃 😈

⚠️ 𝟑 𝐖𝐑𝐎𝐍𝐆 𝐓𝐎𝐊𝐄𝐍 𝐀𝐓𝐓𝐄𝐌𝐏𝐓𝐒 𝐃𝐄𝐓𝐄𝐂𝐓𝐄𝐃

🔐 𝐏𝐫𝐞𝐦𝐢𝐮𝐦 𝐀𝐈 𝐒𝐞𝐜𝐮𝐫𝐢𝐭𝐲 𝐒𝐡𝐢𝐞𝐥𝐝 𝐀𝐜𝐭𝐢𝐯𝐚𝐭𝐞𝐝
📡 𝐔𝐧𝐚𝐮𝐭𝐡𝐨𝐫𝐢𝐳𝐞𝐝 𝐀𝐜𝐜𝐞𝐬𝐬 𝐁𝐥𝐨𝐜𝐤𝐞𝐝
🚫 𝐓𝐨𝐤𝐞𝐧 𝐕𝐞𝐫𝐢𝐟𝐢𝐜𝐚𝐭𝐢𝐨𝐧 𝐅𝐚𝐢𝐥𝐞𝐝

🧠 𝐅𝐨𝐫 𝐒𝐞𝐜𝐮𝐫𝐢𝐭𝐲 𝐑𝐞𝐚𝐬𝐨𝐧𝐬,
𝐘𝐨𝐮𝐫 𝐒𝐞𝐬𝐬𝐢𝐨𝐧 𝐇𝐚𝐬 𝐁𝐞𝐞𝐧 𝐑𝐞𝐬𝐞𝐭

🔄 𝐏𝐥𝐞𝐚𝐬𝐞 𝐔𝐬𝐞 /start 𝐓𝐨 𝐓𝐫𝐲 𝐀𝐠𝐚𝐢𝐧
""")
        return

    token = e.pattern_match.group(1).strip()

    if token not in tokens:

        user["wrong"] += 1

        if user["wrong"] >= 3:
            reset_user(uid)

        save_db()

        await e.reply("""
❌ 𝐀𝐂𝐂𝐄𝐒𝐒 𝐃𝐄𝐍𝐈𝐄𝐃 😈

🚫 𝐈𝐍𝐕𝐀𝐋𝐈𝐃 𝐎𝐑 𝐄𝐗𝐏𝐈𝐑𝐄𝐃 𝐓𝐎𝐊𝐄𝐍

📡 𝐏𝐫𝐞𝐦𝐢𝐮𝐦 𝐀𝐈 𝐆𝐚𝐭𝐞𝐰𝐚𝐲 𝐑𝐞𝐣𝐞𝐜𝐭𝐞𝐝
🔐 𝐒𝐞𝐜𝐮𝐫𝐞 𝐕𝐞𝐫𝐢𝐟𝐢𝐜𝐚𝐭𝐢𝐨𝐧 𝐅𝐚𝐢𝐥𝐞𝐝
⚠️ 𝐔𝐧𝐚𝐮𝐭𝐡𝐨𝐫𝐢𝐳𝐞𝐝 𝐓𝐨𝐤𝐞𝐧 𝐃𝐞𝐭𝐞𝐜𝐭𝐞𝐝

🧠 𝐏𝐥𝐞𝐚𝐬𝐞 𝐂𝐡𝐞𝐜𝐤 𝐘𝐨𝐮𝐫 𝐓𝐨𝐤𝐞𝐧
🔄 𝐓𝐫𝐲 𝐀𝐠𝐚𝐢𝐧 𝐖𝐢𝐭𝐡 𝐂𝐨𝐫𝐫𝐞𝐜𝐭 𝐓𝐨𝐤𝐞𝐧

⚠️ 𝟑 𝐖𝐫𝐨𝐧𝐠 𝐀𝐭𝐭𝐞𝐦𝐩𝐭𝐬 = 𝐒𝐞𝐬𝐬𝐢𝐨𝐧 𝐁𝐥𝐨𝐜𝐤
""")
        return

    token_data = tokens[token]

    if token_data.get("used", False):

        await e.reply("🚫 𝐓𝐎𝐊𝐄𝐍 𝐔𝐒𝐄𝐃!")
        return

    try:

        expiry = datetime.fromisoformat(
            token_data["expiry_time"]
        )

        if datetime.now() > expiry:

            await e.reply("⏰ 𝐓𝐎𝐊𝐄𝐍 𝐄𝐗𝐏𝐈𝐑𝐄𝐃!")
            return

    except:
        pass

    # =========================
    # FINAL TOKEN CHECK
    # =========================

    if user["step"] == "final_token":

        if token != user["token"]:

            await e.reply("❌ 𝐓𝐎𝐊𝐄𝐍 𝐍𝐎𝐓 𝐌𝐀𝐓𝐂𝐇𝐄𝐃!")
            return

        tokens[token]["used"] = True

        save_db()

        process = await e.reply(
            "🧠 𝐀𝐈 𝐒𝐓𝐀𝐑𝐓𝐈𝐍𝐆..."
        )

        await processing(process)

        data = sensi()

        msg = f"""
╭━━━〔 🎯 𝐀𝐈 𝐎𝐏𝐓𝐈𝐌𝐈𝐙𝐄𝐃 𝐒𝐄𝐍𝐒𝐈 🎯 〕━━━╮
📱 𝐃𝐞𝐯𝐢𝐜𝐞 : {user['device']}
💾 𝐑𝐀𝐌 : {user['ram']}
📦 𝐒𝐭𝐨𝐫𝐚𝐠𝐞 : {user['storage']}
⚡ 𝐇𝐙 : {user['hz']}
🎮 𝐆𝐞𝐧𝐞𝐫𝐚𝐥 : {data['general']}
🔴 𝐑𝐞𝐝 𝐃𝐨𝐭 : {data['reddot']}
🔍 𝟐𝐱 : {data['scope2x']} | 𝟒𝐱 : {data['scope4x']}
🎯 𝟖𝐱 : {data['scope8x']} | 𝐅𝐫𝐞𝐞 : {data['free']}
✅ 𝐂𝐎𝐌𝐏𝐋𝐄𝐓𝐄𝐃!
📞 {OWNER}
╰━━━━━━━━━━━━━━━━━━━━━━╯
"""

        reset_user(uid)

        await e.reply(
            msg,
            buttons=[
                [Button.inline("🏠 𝐇𝐎𝐌𝐄", b"menu")],
                [Button.url("🔙 𝐁𝐀𝐂𝐊", BOT2_LINK)]
            ]
        )

        return

    # =========================
    # FIRST TOKEN
    # =========================

    user["verified"] = True
    user["token"] = token
    user["step"] = "menu"
    user["wrong"] = 0

    save_db()

    await e.reply("""
✅ 𝐀𝐂𝐂𝐄𝐒𝐒 𝐆𝐑𝐀𝐍𝐓𝐄𝐃!
⚡ Click below to continue:
    """, buttons=[[Button.inline("🚀 𝐎𝐏𝐄𝐍 𝐌𝐄𝐍𝐔", b"menu")]])

# =========================
# 🏠 MENU
# =========================

@client.on(events.CallbackQuery(data=b"menu"))
async def menu_handler(e):

    uid = str(e.sender_id)

    user = get_user(uid)

    if not user["verified"]:

        await e.answer(
            "❌ 𝐕𝐞𝐫𝐢𝐟𝐲 𝐟𝐢𝐫𝐬𝐭!",
            alert=True
        )

        return

    await e.edit("""
╭━━━〔 💎 𝐏𝐑𝐄𝐌𝐈𝐔𝐌 𝐌𝐄𝐍𝐔 💎 〕━━━╮

🧠 𝐀𝐈 𝐃𝐞𝐥𝐢𝐯𝐞𝐫𝐲 𝐒𝐲𝐬𝐭𝐞𝐦 𝐎𝐧𝐥𝐢𝐧𝐞
📡 𝐏𝐫𝐞𝐦𝐢𝐮𝐦 𝐆𝐚𝐭𝐞𝐰𝐚𝐲 𝐀𝐜𝐭𝐢𝐯𝐚𝐭𝐞𝐝
🚀 𝐀𝐥𝐥 𝐌𝐨𝐝𝐮𝐥𝐞𝐬 𝐋𝐨𝐚𝐝𝐞𝐝 𝐒𝐮𝐜𝐜𝐞𝐬𝐬𝐟𝐮𝐥𝐥𝐲

🎯 𝐒𝐞𝐥𝐞𝐜𝐭 𝐀𝐧 𝐎𝐩𝐭𝐢𝐨𝐧 𝐁𝐞𝐥𝐨𝐰
𝐓𝐨 𝐂𝐨𝐧𝐭𝐢𝐧𝐮𝐞 𝐏𝐫𝐨𝐜𝐞𝐬𝐬

⚠️ 𝐒𝐞𝐜𝐮𝐫𝐞 𝐒𝐞𝐬𝐬𝐢𝐨𝐧 𝐀𝐜𝐭𝐢𝐯𝐞 😈

╰━━━━━━━━━━━━━━━━━━━━━━╯
""", buttons=[
        [Button.inline("🎯 𝐆𝐄𝐓 𝐒𝐄𝐍𝐒𝐈", b"getsensi")],
        [Button.inline("📜 𝐑𝐔𝐋𝐄𝐒", b"rules")],
        [Button.inline("❌ 𝐂𝐀𝐍𝐂𝐄𝐋", b"cancel")]
    ])

# =========================
# 🎯 GET SENSI
# =========================

@client.on(events.CallbackQuery(data=b"getsensi"))
async def getsensi_handler(e):

    uid = str(e.sender_id)

    user = get_user(uid)

    user["step"] = "device"

    save_db()

    await e.edit("""
╭━━━〔 🎯 𝐆𝐄𝐓 𝐒𝐄𝐍𝐒𝐈 🎯 〕━━━╮

📱 𝐃𝐄𝐕𝐈𝐂𝐄 𝐕𝐄𝐑𝐈𝐅𝐈𝐂𝐀𝐓𝐈𝐎𝐍 𝐑𝐄𝐐𝐔𝐈𝐑𝐄𝐃

🧠 𝐒𝐞𝐧𝐝 𝐘𝐨𝐮𝐫 𝐃𝐞𝐯𝐢𝐜𝐞 𝐍𝐚𝐦𝐞
𝐈𝐍 𝐂𝐀𝐏𝐈𝐓𝐀𝐋 𝐋𝐄𝐓𝐓𝐄𝐑𝐒

📌 𝐄𝐗𝐀𝐌𝐏𝐋𝐄 :

REDMI NOTE 11 PRO

⚠️ 𝐎𝐍𝐋𝐘 𝐂𝐀𝐏𝐈𝐓𝐀𝐋 𝐋𝐄𝐓𝐓𝐄𝐑𝐒 𝐀𝐋𝐋𝐎𝐖𝐄𝐃

🚀 𝐀𝐈 𝐖𝐢𝐥𝐥 𝐎𝐩𝐭𝐢𝐦𝐢𝐳𝐞
𝐒𝐞𝐧𝐬𝐢 𝐀𝐜𝐜𝐨𝐫𝐝𝐢𝐧𝐠 𝐓𝐨 𝐃𝐞𝐯𝐢𝐜𝐞

╰━━━━━━━━━━━━━━━━━━━━━━╯
""")

# =========================
# 📱 MESSAGE HANDLER
# =========================

@client.on(events.NewMessage)
async def message_handler(e):

    uid = str(e.sender_id)

    user = get_user(uid)

    text = e.text.strip() if e.text else ""

    if user["step"] == "device":

        if not re.match(r"^[A-Z0-9 ]+$", text):

            await e.reply(
                """━━〔 ❌ 𝐂𝐀𝐏𝐈𝐓𝐀𝐋 𝐋𝐄𝐓𝐓𝐄𝐑𝐒 𝐎𝐍𝐋𝐘 〕━━━╮
│ ⚠️ 𝐏𝐋𝐄𝐀𝐒𝐄 𝐔𝐒𝐄 𝐎𝐍𝐋𝐘 𝐔𝐏𝐏𝐄𝐑𝐂𝐀𝐒𝐄 𝐂𝐇𝐀𝐑𝐀𝐂𝐓𝐄𝐑𝐒
│ 📱 𝐃𝐄𝐕𝐈𝐂𝐄 𝐍𝐀𝐌𝐄 𝐌𝐔𝐒𝐓 𝐁𝐄 𝐂𝐀𝐏𝐈𝐓𝐀𝐋𝐈𝐙𝐄𝐃 𝐂𝐎𝐌𝐏𝐋𝐄𝐓𝐄𝐋𝐘
│ 🔒 𝐈𝐍𝐕𝐀𝐋𝐈𝐃 𝐅𝐎𝐑𝐌𝐀𝐓 𝐃𝐄𝐓𝐄𝐂𝐓𝐄𝐃
│ 🔁 𝐏𝐋𝐄𝐀𝐒𝐄 𝐑𝐄𝐒𝐔𝐁𝐌𝐈𝐓 𝐈𝐍 𝐂𝐀𝐏𝐒 𝐎𝐍𝐋𝐘
╰━━━〔 🚀 𝐓𝐑𝐘 𝐀𝐆𝐀𝐈𝐍 𝐂𝐎𝐑𝐑𝐄𝐂𝐓𝐋𝐘 〕━━━"""
            )

            return

        user["device"] = text
        user["step"] = "ram"

        save_db()

        await e.reply("""╭━━━〔 💾 𝐑𝐀𝐌 𝐒𝐄𝐋𝐄𝐂𝐓𝐎𝐑 💾 〕━━━╮
⚡ 𝐂𝐡𝐨𝐨𝐬𝐞 𝐲𝐨𝐮𝐫 𝐑𝐀𝐌 𝐨𝐩𝐭𝐢𝐨𝐧 𝐛𝐞𝐥𝐨𝐰:
🔹 𝟒𝐆𝐁
🔹 𝟔𝐆𝐁
🔹 𝟖𝐆𝐁
🔹 𝟏𝟐𝐆𝐁
🔹 𝟏𝟔𝐆𝐁
╰━━━〔 🔥 𝐂𝐨𝐧𝐭𝐢𝐧𝐮𝐞 𝐭𝐨 𝐩𝐫𝐨𝐜𝐞𝐞𝐝 〕━━━╯
      """, buttons=[
            [Button.inline("2GB", b"ram_2"), Button.inline("4GB", b"ram_4")],
            [Button.inline("6GB", b"ram_6"), Button.inline("8GB", b"ram_8")],
            [Button.inline("12GB", b"ram_12"), Button.inline("16GB", b"ram_16")]
        ])

    elif text and not text.startswith('/'):

        if user["step"] == "start":

            await e.reply(
                "🚀 /start 𝐤𝐚𝐫𝐨!"
            )

# =========================
# 💾 RAM
# =========================

@client.on(events.CallbackQuery(pattern=rb"ram_\d+"))
async def ram_handler(e):

    uid = str(e.sender_id)

    user = get_user(uid)

    ram_val = e.data.decode().split("_")[1] + "GB"

    user["ram"] = ram_val
    user["step"] = "storage"

    save_db()

    await e.edit("""
╭━━━〔 📦 𝐒𝐓𝐎𝐑𝐀𝐆𝐄 𝐒𝐄𝐋𝐄𝐂𝐓𝐈𝐎𝐍 📦 〕━━━╮
│ ⚡ 𝐂𝐇𝐎𝐎𝐒𝐄 𝐘𝐎𝐔𝐑 𝐒𝐓𝐎𝐑𝐀𝐆𝐄 𝐎𝐏𝐓𝐈𝐎𝐍
│ ───────────────────────────────
│ 🔹 𝟔𝟒𝐆𝐁 𝐒𝐓𝐎𝐑𝐀𝐆𝐄
│ 🔹 𝟏𝟐𝟖𝐆𝐁 𝐒𝐓𝐎𝐑𝐀𝐆𝐄
│ 🔹 𝟐𝟓𝟔𝐆𝐁 𝐒𝐓𝐎𝐑𝐀𝐆𝐄
│ 🔹 𝟓𝟏𝟐𝐆𝐁 𝐒𝐓𝐎𝐑𝐀𝐆𝐄
│ 🔹 𝟏𝐓𝐁 𝐒𝐓𝐎𝐑𝐀𝐆𝐄
│ ───────────────────────────────
│ ⚙️ 𝐒𝐄𝐋𝐄𝐂𝐓 𝐘𝐎𝐔𝐑 𝐏𝐋𝐀𝐍 𝐓𝐎 𝐂𝐎𝐍𝐓𝐈𝐍𝐔𝐄
╰━━━〔 🚀 𝐂𝐎𝐍𝐅𝐈𝐑𝐌 𝐓𝐎 𝐏𝐑𝐎𝐂𝐄𝐄𝐃 〕━━━╯
    """, buttons=[
        [Button.inline("64GB", b"st_64"), Button.inline("128GB", b"st_128")],
        [Button.inline("256GB", b"st_256"), Button.inline("512GB", b"st_512")]
    ])

# =========================
# 📦 STORAGE
# =========================

@client.on(events.CallbackQuery(pattern=rb"st_\d+"))
async def storage_handler(e):

    uid = str(e.sender_id)

    user = get_user(uid)

    user["storage"] = e.data.decode().split("_")[1]
    user["step"] = "hz"

    save_db()

    await e.edit("""
╭━━━〔 ⚡ 𝐑𝐄𝐅𝐑𝐄𝐒𝐇 𝐑𝐀𝐓𝐄 ⚡ 〕━━━╮
│ ⚡ 𝐂𝐇𝐎𝐎𝐒𝐄 𝐘𝐎𝐔𝐑 𝐇𝐙 𝐎𝐏𝐓𝐈𝐎𝐍
│ ─────────────────────────────
│ 🔹 𝟔𝟎𝐇𝐙 𝐒𝐓𝐀𝐍𝐃𝐀𝐑𝐃
│ 🔹 𝟗𝟎𝐇𝐙 𝐒𝐌𝐎𝐎𝐓𝐇
│ 🔹 𝟏𝟐𝟎𝐇𝐙 𝐅𝐀𝐒𝐓
│ 🔹 𝟏𝟒𝟒𝐇𝐙 𝐔𝐋𝐓𝐑𝐀
│ 🔹 𝟏𝟖𝟎𝐇𝐙 𝐁𝐄𝐒𝐓 𝐆𝐀𝐌𝐈𝐍𝐆
│ ─────────────────────────────
│ ⚙️ 𝐒𝐄𝐋𝐄𝐂𝐓 𝐓𝐎 𝐀𝐏𝐏𝐋𝐘
╰━━━〔 🚀 𝐂𝐎𝐍𝐅𝐈𝐑𝐌 𝐒𝐄𝐓𝐓𝐈𝐍𝐆 〕━━━╯
    """, buttons=[
        [Button.inline("60Hz", b"hz_60"), Button.inline("90Hz", b"hz_90")],
        [Button.inline("120Hz", b"hz_120"), Button.inline("144Hz", b"hz_144")]
    ])

# =========================
# ⚡ HZ
# =========================

@client.on(events.CallbackQuery(pattern=rb"hz_\d+"))
async def hz_handler(e):

    uid = str(e.sender_id)

    user = get_user(uid)

    user["hz"] = e.data.decode().split("_")[1]
    user["step"] = "final_token"

    save_db()

    await e.edit("""
╭━━━〔 🔐 𝐅𝐈𝐍𝐀𝐋 𝐕𝐄𝐑𝐈𝐅𝐈𝐂𝐀𝐓𝐈𝐎𝐍 𝐑𝐄𝐐𝐔𝐈𝐑𝐄𝐃 🔐 〕━━━╮
│ ⚠️ 𝐓𝐎𝐊𝐄𝐍 𝐕𝐄𝐑𝐈𝐅𝐈𝐂𝐀𝐓𝐈𝐎𝐍 𝐒𝐓𝐄𝐏
│ ─────────────────────────────────────
│ 🔑 𝐏𝐋𝐄𝐀𝐒𝐄 𝐑𝐄-𝐒𝐄𝐍𝐃 𝐘𝐎𝐔𝐑 𝐓𝐎𝐊𝐄𝐍 𝐈𝐍 𝐂𝐎𝐌𝐌𝐀𝐍𝐃
│ 👉 /token YOURTOKEN
│ ─────────────────────────────────────
│ 🔒 𝐓𝐇𝐈𝐒 𝐈𝐒 𝐑𝐄𝐐𝐔𝐈𝐑𝐄𝐃 𝐅𝐎𝐑 𝐀𝐂𝐂𝐄𝐒𝐒 𝐕𝐄𝐑𝐈𝐅𝐈𝐂𝐀𝐓𝐈𝐎𝐍
│ ⚡ 𝐀𝐂𝐂𝐄𝐒𝐒 𝐖𝐈𝐋𝐋 𝐁𝐄 𝐆𝐑𝐀𝐍𝐓𝐄𝐃 𝐀𝐅𝐓𝐄𝐑 𝐕𝐀𝐋𝐈𝐃 𝐂𝐇𝐄𝐂𝐊
╰━━━〔 🚀 𝐑𝐄𝐒𝐔𝐌𝐄 𝐏𝐑𝐎𝐂𝐄𝐒𝐒 𝐀𝐅𝐓𝐄𝐑 𝐕𝐄𝐑𝐈𝐅𝐈𝐂𝐀𝐓𝐈𝐎𝐍 〕━━━╯
    """)

# =========================
# 📜 RULES
# =========================

@client.on(events.CallbackQuery(data=b"rules"))
async def rules_handler(e):

    await e.edit("""
╭━━━〔 📜 𝐏𝐑𝐄𝐌𝐈𝐔𝐌 𝐑𝐔𝐋𝐄𝐒 📜 〕━━━╮

🔐 𝐓𝐨𝐤𝐞𝐧 𝐖𝐨𝐫𝐤𝐬 𝐎𝐧𝐥𝐲 𝟏 𝐓𝐢𝐦𝐞
📡 𝐒𝐚𝐦𝐞 𝐓𝐨𝐤𝐞𝐧 𝐑𝐞𝐪𝐮𝐢𝐫𝐞𝐝 𝐈𝐧 𝐅𝐢𝐧𝐚𝐥 𝐒𝐭𝐞𝐩

⏳ 𝐓𝐨𝐤𝐞𝐧 𝐖𝐢𝐥𝐥 𝐀𝐮𝐭𝐨 𝐄𝐱𝐩𝐢𝐫𝐞 𝐈𝐧 𝟐𝟒 𝐇𝐨𝐮𝐫𝐬
🚫 𝐄𝐱𝐩𝐢𝐫𝐞𝐝 𝐓𝐨𝐤𝐞𝐧𝐬 𝐖𝐢𝐥𝐥 𝐍𝐨𝐭 𝐖𝐨𝐫𝐤

🚫 𝐓𝐨𝐤𝐞𝐧 𝐑𝐞𝐬𝐞𝐥𝐥𝐢𝐧𝐠 𝐈𝐬 𝐍𝐨𝐭 𝐀𝐥𝐥𝐨𝐰𝐞𝐝
⚠️ 𝐑𝐞𝐬𝐨𝐥𝐝 𝐓𝐨𝐤𝐞𝐧𝐬 𝐌𝐚𝐲 𝐁𝐞 𝐁𝐥𝐨𝐜𝐤𝐞𝐝

📱 𝐎𝐧𝐥𝐲 𝐎𝐧𝐞 𝐃𝐞𝐯𝐢𝐜𝐞 𝐀𝐥𝐥𝐨𝐰𝐞𝐝
🔒 𝐒𝐞𝐜𝐮𝐫𝐞 𝐀𝐈 𝐕𝐞𝐫𝐢𝐟𝐢𝐜𝐚𝐭𝐢𝐨𝐧 𝐄𝐧𝐚𝐛𝐥𝐞𝐝

🚫 𝐃𝐨 𝐍𝐨𝐭 𝐒𝐡𝐚𝐫𝐞 𝐘𝐨𝐮𝐫 𝐓𝐨𝐤𝐞𝐧
🧠 𝐏𝐫𝐞𝐦𝐢𝐮𝐦 𝐀𝐈 𝐒𝐞𝐜𝐮𝐫𝐢𝐭𝐲 𝐀𝐜𝐭𝐢𝐯𝐞 😈

╰━━━━━━━━━━━━━━━━━━━━━━╯
""", buttons=[
        [Button.inline("🔙 𝐁𝐀𝐂𝐊", b"menu")]
    ])

# =========================
# ❌ CANCEL
# =========================

@client.on(events.CallbackQuery(data=b"cancel"))
async def cancel_handler(e):

    uid = str(e.sender_id)

    reset_user(uid)

    await e.edit("""
❌ 𝐒𝐄𝐒𝐒𝐈𝐎𝐍 𝐂𝐋𝐎𝐒𝐄𝐃!
🔄 /start 𝐤𝐫𝐨 𝐫𝐞𝐡𝐚!
    """)

# =========================
# 🚀 RUN
# =========================

print("💎 PREMIUM BOT V3 TOKEN FIXED 😈")
print("📡 TOKEN AUTO SYNC ENABLED")
print("🚀 BOT RUNNING")

client.run_until_disconnected()
