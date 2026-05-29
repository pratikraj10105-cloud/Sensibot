from telethon import TelegramClient, events, Button
import qrcode
import json
import os
import asyncio
import random
import string
from datetime import datetime

# =========================
# 𝐂𝐎𝐍𝐅𝐈𝐆
# =========================

api_id = 37501751
api_hash = "795ac6fbfd091e3ded2475e4671f0ad0"
bot_token = "8707411447:AAHv-iHG9K4ws3xeFw_iRGCoGLsBJxSsigY"

OWNER_ID = 6859793726
OWNER_USERNAME = "Vault_With_Pratik"
BOT_USERNAME = "sensi_freefirev26bot"
BOT_ID = 8707411447
GROUP_LINK = "https://t.me/EliteHubZone"
UPI_ID = "pratikraj10105-1@okaxis"

DB_FILE = "data.json"

# =========================
# 𝗗𝗕 𝗦𝗬𝗦𝗧𝗘𝗠
# =========================

def load_db():

    if not os.path.exists(DB_FILE):
        return {}

    try:
        with open(DB_FILE, "r") as f:
            return json.load(f)

    except:
        return {}

def save_db(data):

    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=4)

db = load_db()

active_process = {}

# =========================
# 𝐓𝐎𝐊𝐄𝐍 𝐆𝐄𝐍
# =========================

def gen_token():

    return ''.join(
        random.choices(
            string.ascii_uppercase + string.digits,
            k=18
        )
    )

# =========================
# 𝐂𝐋𝐈𝐄𝐍𝐓
# =========================

client = TelegramClient(
    "bot",
    api_id,
    api_hash
).start(bot_token=bot_token)

# =========================
# 𝐒𝐓𝐀𝐑𝐓
# =========================

@client.on(events.NewMessage(pattern="/start"))
async def start(e):

    uid = str(e.sender_id)

    if uid not in db:
        db[uid] = {}

    db[uid]["step"] = "home"

    save_db(db)

    msg = """
╔═══❖•ೋ° °ೋ•❖═══╗

🚀 𝗘𝗟𝗜𝗧𝗘 𝐀𝐈 𝗦𝗬𝗦𝗧𝗘𝗠 🇧‌🇴‌🇹‌

💼 • 𝐀𝐝𝐯𝐚𝐧𝐜𝐞𝐝 AI based service built with smart automation
💼 • 𝗣𝗿𝗼 level gameplay optimization engine
💼 • ꜰᴀsᴛ secure delivery system enabled
💼 • 𝐒𝐦𝐨𝐨𝐭𝐡 performance with lag free structure
💼 • 𝗧𝗿𝘂𝘀𝘁𝗲𝗱 by multiple users everyday

📊 𝐏𝐫𝐞𝐦𝐢𝐮𝐦 𝐒𝐞𝐫𝐯𝐢𝐜𝐞 𝐎𝐧𝐥𝐢𝐧𝐞 😈

╚═══❖•ೋ° °ೋ•❖═══╝
"""

    await e.reply(
        msg,
        buttons=[
            [Button.inline("💳 𝗕𝗨𝗬 𝗦𝗘𝗡𝗦𝗜", b"buy")],
            [Button.url("👤 𝐇𝐄𝐋𝐏", f"https://t.me/{OWNER_USERNAME}")],
            [Button.inline("📊 𝐇𝐎𝗪 𝗪𝗢𝗥𝗞𝗦", b"how")]
        ]
    )

# =========================
# 𝗛𝗢𝗪 𝗪𝗢𝗥𝗞𝗦
# =========================

@client.on(events.CallbackQuery(data=b"how"))
async def how(e):

    msg = """
╔═══❖•ೋ° °ೋ•❖═══╗

📊 𝗛𝗢𝗪 𝗦𝗘𝗡𝗦𝗜 𝗪𝗢𝗥𝗞𝗦 🇧‌🇴‌🇹‌

💼 • 𝐇𝐢𝐠𝐡 sensi gives faster drag movement
💼 • 𝗙𝗮𝘀𝘁 aiming with better control response
💼 • ꜱᴍᴏᴏᴛʜ recoil balancing enabled
💼 • 𝐀𝐈 optimized stability system active

📊 𝗣𝗿𝗼 𝗟𝗲𝘃𝗲𝗹 𝗘𝘅𝗽𝗲𝗿𝗶𝗲𝗻𝗰𝗲 😈

╚═══❖•ೋ° °ೋ•❖═══╝
"""

    await e.edit(msg)

# =========================
# 𝐁𝐔𝐘
# =========================

@client.on(events.CallbackQuery(data=b"buy"))
async def buy(e):

    uid = str(e.sender_id)

    if uid not in db:
        db[uid] = {}

    db[uid]["step"] = "select"

    save_db(db)

    msg = """
╔═══❖•ೋ° °ೋ•❖═══╗

💼 𝗦𝗘𝗟𝗘𝗖𝗧 𝗣𝗔𝗖𝗞 🇧‌🇴‌🇹‌

💼 • 𝐂𝐡𝐨𝐨𝐬𝐞 your premium gameplay pack
💼 • 𝗔𝗜 optimized sensitivity system
💼 • ꜰᴀsᴛ delivery and secure verification

╚═══❖•ೋ° °ೋ•❖═══╝
"""

    await e.edit(
        msg,
        buttons=[
            [Button.inline("49₹ HIGH", b"p1")],
            [Button.inline("99₹ CONFIG", b"p2")],
            [Button.inline("299₹ BRAZIL", b"p3")]
        ]
    )

# =========================
# 𝗣𝗔𝗖𝗞
# =========================

async def pack(e, name, price):

    uid = str(e.sender_id)

    db[uid]["pack"] = name
    db[uid]["price"] = price

    save_db(db)

    msg = f"""
╔═══❖•ೋ° °ೋ•❖═══╗

💼 {name} 🇧‌🇴‌🇹‌

💼 • 𝗣𝗿𝗼 gameplay optimization active
💼 • 𝐅𝐚𝐬𝐭 touch response enabled
💼 • ꜱᴍᴏᴏᴛʜ drag control system

╚═══❖•ೋ° °ೋ•❖═══╝
"""

    await e.edit(
        msg,
        buttons=[
            [Button.inline("💳 𝐁𝐔𝐘", b"bill")]
        ]
    )

@client.on(events.CallbackQuery(data=b"p1"))
async def p1(e):
    await pack(e, "HIGH SENSI", 49)

@client.on(events.CallbackQuery(data=b"p2"))
async def p2(e):
    await pack(e, "CONFIG SENSI", 99)

@client.on(events.CallbackQuery(data=b"p3"))
async def p3(e):
    await pack(e, "BRAZILIAN SENSI", 299)

# =========================
# 𝗕𝗜𝗟𝗟
# =========================

@client.on(events.CallbackQuery(data=b"bill"))
async def bill(e):

    uid = str(e.sender_id)

    d = db[uid]

    total = d["price"] + 10

    now = datetime.now()

    bill_text = f"""
╔═══❖•ೋ° °ೋ•❖═══╗

💼 {d['pack']}

📌 CUSTOMER DETAILS
• {e.sender.first_name}
• {uid}

📌 PACK DETAILS
• {d['pack']}
• ₹{d['price']}

📌 BILL
• GST ₹10
• TOTAL ₹{total}
• {now.strftime("%H:%M")}
• {now.strftime("%d-%m-%Y")}

╚═══❖•ೋ° °ೋ•❖═══╝
"""

    db[uid]["bill_text"] = bill_text

    save_db(db)

    await e.edit(
        bill_text,
        buttons=[
            [Button.inline("💳 𝗣𝗔𝗬 𝗡𝗢𝗪", b"pay")]
        ]
    )

# =========================
# 𝐏𝐀𝐘
# =========================

@client.on(events.CallbackQuery(data=b"pay"))
async def pay(e):

    uid = str(e.sender_id)

    d = db[uid]

    total = d["price"] + 10

    qr = qrcode.make(
        f"upi://pay?pa={UPI_ID}&am={total}"
    )

    qr.save("qr.png")

    db[uid]["step"] = "utr"

    save_db(db)

    await client.send_file(
        e.sender_id,
        "qr.png",
        caption=f"""
💳 𝗣𝗔𝗬𝗠𝗘𝗡𝗧

📦 Pack : {d['pack']}
💰 Total : ₹{total}

📌 𝐒𝐞𝐧𝐝 12 𝐝𝐢𝐠𝐢𝐭 𝐔𝐓𝐑 𝐧𝐨𝐰
"""
    )

# =========================
# 𝐌𝐀𝐈𝐍 𝐇𝐀𝐍𝐃𝐋𝐄𝐑
# =========================

@client.on(events.NewMessage)
async def handler(e):

    uid = str(e.sender_id)

    if uid not in db:
        return

    step = db[uid].get("step")

    # UTR
    if step == "utr":

        if not e.text:
            return

        if e.text.startswith("/"):
            return

        if e.text.isdigit() and len(e.text) == 12:

            db[uid]["utr"] = e.text
            db[uid]["step"] = "ss"

            save_db(db)

            await e.reply(
                """
📸 𝗦𝗘𝗡𝗗 𝗣𝗔𝗬𝗠𝗘𝗡𝗧 𝗦𝗦 𝗡𝗢𝗪 😈
"""
            )

        else:

            await e.reply(
                """
❌ 𝐎𝐍𝐋𝐘 12 𝐃𝐈𝐆𝐈𝐓 𝐔𝐓𝐑 𝐀𝐋𝐋𝐎𝗪𝐄𝐃
"""
            )

    # SCREENSHOT
    elif step == "ss":

        if not e.photo:
            return

        await client.forward_messages(
            OWNER_ID,
            e.message
        )

        await client.send_message(
            OWNER_ID,
            db[uid]["bill_text"]
        )

        active_process[uid] = True

        msg = await e.reply(
            """
🧠 𝗔𝗜 𝗣𝗥𝗢𝗖𝗘𝗦𝗦𝗜𝗡𝗚 : 1%
[░░░░░░░░░░]
"""
        )

        async def process():

            for i in range(2, 101):

                if not active_process.get(uid):
                    break

                bar = "▓" * (i // 10) + "░" * (10 - (i // 10))

                try:

                    await msg.edit(
                        f"""
🧠 𝗔𝗜 𝗣𝗥𝗢𝗖𝗘𝗦𝗦𝗜𝗡𝗚 : {i}%
[{bar}]
"""
                    )

                except:
                    pass

                await asyncio.sleep(2)

        asyncio.create_task(process())

        db[uid]["step"] = "wait"

        save_db(db)

# =========================
# 𝐀𝐃𝐌𝐈𝐍 𝐃𝐎𝐍𝐄
# =========================

@client.on(events.NewMessage(pattern=r"/done (.+)"))
async def done(e):

    if e.sender_id != OWNER_ID:
        return

    uid = e.pattern_match.group(1)

    if uid not in db:
        return

    active_process[uid] = False

    token = gen_token()

    # =========================
    # MAIN FIX
    # =========================

    db[uid]["token"] = {
        "value": token,
        "used": False,
        "created": str(datetime.now())
    }

    save_db(db)

    await client.send_message(
        int(uid),
        f"""
✅ 𝗣𝗔𝗬𝗠𝗘𝗡𝗧 𝗦𝗨𝗖𝗖𝗘𝗦𝗦 😈

🔐 𝐘𝐎𝐔𝐑 𝐓𝐎𝐊𝐄𝐍 :

`{token}`

⚠️ 𝐃𝐎 𝐍𝐎𝐓 𝐒𝐇𝐀𝐑𝐄
""",
        buttons=[
            [
                Button.url(
                    "🚀 𝗡𝗘𝗫𝗧 𝗕𝗢𝗧",
                    f"https://t.me/providersensibot?start={token}"
                )
            ]
        ]
    )

# =========================
# 𝐀𝐃𝐌𝐈𝐍 𝐍𝐎
# =========================

@client.on(events.NewMessage(pattern=r"/no (.+)"))
async def no(e):

    if e.sender_id != OWNER_ID:
        return

    uid = e.pattern_match.group(1)

    active_process[uid] = False

    await client.send_message(
        int(uid),
        """
❌ 𝗣𝗔𝗬𝗠𝗘𝗡𝗧 𝗙𝗔𝗜𝗟𝗘𝗗
"""
    )

# =========================
# 𝐑𝐔𝐍
# =========================

print("💎 𝗕𝗢𝗧 𝗥𝗨𝗡𝗡𝗜𝗡𝗚 😈")

client.run_until_disconnected()
