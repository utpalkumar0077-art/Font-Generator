# -*- coding: utf-8 -*-
# Telegram Text Style Bot - single file
# Install:
#   pip install python-telegram-bot==21.6
# Run:
#   python bot.py

import logging
from pathlib import Path
from telegram import Update, ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import (
    Application, CommandHandler, MessageHandler, ContextTypes, filters
)

BOT_TOKEN = "9238752097:AAFbavk-fnid5GgUVjltWo8wgTDsGJVBJKg"

FONT_DIR = Path("uploaded_fonts")
FONT_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    level=logging.INFO
)
logging.getLogger("httpx").setLevel(logging.WARNING)

MENU = ReplyKeyboardMarkup(
    [
        [KeyboardButton("✨ Style Text"), KeyboardButton("📤 Upload Font")],
        [KeyboardButton("🎨 Text Styles"), KeyboardButton("ℹ️ Help")]
    ],
    resize_keyboard=True
)

# Unicode font styles: these transform supported Latin letters and digits.
# Bengali letters generally remain unchanged because Unicode has no equivalent
# decorative alphabet set for most Bengali characters.
STYLE_MAPS = {
    "Bold": {
        "A":"𝐀","B":"𝐁","C":"𝐂","D":"𝐃","E":"𝐄","F":"𝐅","G":"𝐆","H":"𝐇","I":"𝐈","J":"𝐉",
        "K":"𝐊","L":"𝐋","M":"𝐌","N":"𝐍","O":"𝐎","P":"𝐏","Q":"𝐐","R":"𝐑","S":"𝐒","T":"𝐓",
        "U":"𝐔","V":"𝐕","W":"𝐖","X":"𝐗","Y":"𝐘","Z":"𝐙",
        "a":"𝐚","b":"𝐛","c":"𝐜","d":"𝐝","e":"𝐞","f":"𝐟","g":"𝐠","h":"𝐡","i":"𝐢","j":"𝐣",
        "k":"𝐤","l":"𝐥","m":"𝐦","n":"𝐧","o":"𝐨","p":"𝐩","q":"𝐪","r":"𝐫","s":"𝐬","t":"𝐭",
        "u":"𝐮","v":"𝐯","w":"𝐰","x":"𝐱","y":"𝐲","z":"𝐳",
        "0":"𝟎","1":"𝟏","2":"𝟐","3":"𝟑","4":"𝟒","5":"𝟓","6":"𝟔","7":"𝟕","8":"𝟖","9":"𝟗"
    },
    "Italic": {
        "A":"𝐴","B":"𝐵","C":"𝐶","D":"𝐷","E":"𝐸","F":"𝐹","G":"𝐺","H":"𝐻","I":"𝐼","J":"𝐽",
        "K":"𝐾","L":"𝐿","M":"𝑀","N":"𝑁","O":"𝑂","P":"𝑃","Q":"𝑄","R":"𝑅","S":"𝑆","T":"𝑇",
        "U":"𝑈","V":"𝑉","W":"𝑊","X":"𝑋","Y":"𝑌","Z":"𝑍",
        "a":"𝑎","b":"𝑏","c":"𝑐","d":"𝑑","e":"𝑒","f":"𝑓","g":"𝑔","h":"ℎ","i":"𝑖","j":"𝑗",
        "k":"𝑘","l":"𝑙","m":"𝑚","n":"𝑛","o":"𝑜","p":"𝑝","q":"𝑞","r":"𝑟","s":"𝑠","t":"𝑡",
        "u":"𝑢","v":"𝑣","w":"𝑤","x":"𝑥","y":"𝑦","z":"𝑧"
    },
    "Bold Italic": {
        "A":"𝑨","B":"𝑩","C":"𝑪","D":"𝑫","E":"𝑬","F":"𝑭","G":"𝑮","H":"𝑯","I":"𝑰","J":"𝑱",
        "K":"𝑲","L":"𝑳","M":"𝑴","N":"𝑵","O":"𝑶","P":"𝑷","Q":"𝑸","R":"𝑹","S":"𝑺","T":"𝑻",
        "U":"𝑼","V":"𝑽","W":"𝑾","X":"𝑿","Y":"𝒀","Z":"𝒁",
        "a":"𝒂","b":"𝒃","c":"𝒄","d":"𝒅","e":"𝒆","f":"𝒇","g":"𝒈","h":"𝒉","i":"𝒊","j":"𝒋",
        "k":"𝒌","l":"𝒍","m":"𝒎","n":"𝒏","o":"𝒐","p":"𝒑","q":"𝒒","r":"𝒓","s":"𝒔","t":"𝒕",
        "u":"𝒖","v":"𝒗","w":"𝒘","x":"𝒙","y":"𝒚","z":"𝒛"
    },
    "Double": {
        "A":"𝔸","B":"𝔹","C":"ℂ","D":"𝔻","E":"𝔼","F":"𝔽","G":"𝔾","H":"ℍ","I":"𝕀","J":"𝕁",
        "K":"𝕂","L":"𝕃","M":"𝕄","N":"ℕ","O":"𝕆","P":"ℙ","Q":"ℚ","R":"ℝ","S":"𝕊","T":"𝕋",
        "U":"𝕌","V":"𝕍","W":"𝕎","X":"𝕏","Y":"𝕐","Z":"ℤ",
        "a":"𝕒","b":"𝕓","c":"𝕔","d":"𝕕","e":"𝕖","f":"𝕗","g":"𝕘","h":"𝕙","i":"𝕚","j":"𝕛",
        "k":"𝕜","l":"𝕝","m":"𝕞","n":"𝕟","o":"𝕠","p":"𝕡","q":"𝕢","r":"𝕣","s":"𝕤","t":"𝕥",
        "u":"𝕦","v":"𝕧","w":"𝕨","x":"𝕩","y":"𝕪","z":"𝕫",
        "0":"𝟘","1":"𝟙","2":"𝟚","3":"𝟛","4":"𝟜","5":"𝟝","6":"𝟞","7":"𝟟","8":"𝟠","9":"𝟡"
    },
    "Monospace": {
        "A":"𝙰","B":"𝙱","C":"𝙲","D":"𝙳","E":"𝙴","F":"𝙵","G":"𝙶","H":"𝙷","I":"𝙸","J":"𝙹",
        "K":"𝙺","L":"𝙻","M":"𝙼","N":"𝙽","O":"𝙾","P":"𝙿","Q":"𝚀","R":"𝚁","S":"𝚂","T":"𝚃",
        "U":"𝚄","V":"𝚅","W":"𝚆","X":"𝚇","Y":"𝚈","Z":"𝚉",
        "a":"𝚊","b":"𝚋","c":"𝚌","d":"𝚍","e":"𝚎","f":"𝚏","g":"𝚐","h":"𝚑","i":"𝚒","j":"𝚓",
        "k":"𝚔","l":"𝚕","m":"𝚖","n":"𝚗","o":"𝚘","p":"𝚙","q":"𝚚","r":"𝚛","s":"𝚜","t":"𝚝",
        "u":"𝚞","v":"𝚟","w":"𝚠","x":"𝚡","y":"𝚢","z":"𝚣",
        "0":"𝟶","1":"𝟷","2":"𝟸","3":"𝟹","4":"𝟺","5":"𝟻","6":"𝟼","7":"𝟽","8":"𝟾","9":"𝟿"
    }
}

DECORATIONS = [
    ("✨ {text} ✨", "Sparkle"),
    ("꧁༺ {text} ༻꧂", "Royal"),
    ("『 {text} 』", "Frame"),
    ("★彡 {text} 彡★", "Star"),
    ("♥ {text} ♥", "Love"),
    ("【 {text} 】", "Bold Frame"),
    ("༄ {text} ࿐", "Fancy"),
    ("➳ {text} ➳", "Arrow"),
]

def apply_map(text, mapping):
    return "".join(mapping.get(ch, ch) for ch in text)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    await update.message.reply_text(
        "✨ *TEXT STYLE BOT* ✨\n\n"
        "আপনার সাধারণ লেখাকে সুন্দর Unicode স্টাইলে সাজিয়ে নিন!\n\n"
        "✍️ Style Text — লেখা স্টাইল করুন\n"
        "📤 Upload Font — TTF/OTF ফন্ট ফাইল রাখুন\n"
        "🎨 Text Styles — স্টাইলের তালিকা\n\n"
        "নিচের মেনু ব্যবহার করুন 👇",
        parse_mode="Markdown",
        reply_markup=MENU
    )

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📖 *ব্যবহারবিধি*\n\n"
        "১. Style Text চাপুন\n"
        "২. আপনার লেখা পাঠান\n"
        "৩. বট কয়েকটি স্টাইল করা টেক্সট পাঠাবে\n"
        "৪. পছন্দের লেখা কপি করুন\n\n"
        "📤 Upload Font দিয়ে .ttf/.otf ফাইল আপলোড করা যায়। "
        "সাধারণ Telegram টেক্সটে কাস্টম ফন্ট সরাসরি প্রয়োগ হয় না; "
        "ফন্ট ফাইল সংরক্ষণ থাকবে, আর টেক্সট Unicode স্টাইলে সাজানো হবে।\n\n"
        "বাংলা অক্ষর সাধারণত একই থাকবে, তবে সিম্বল/ফ্রেম দিয়ে সাজানো যাবে।",
        parse_mode="Markdown",
        reply_markup=MENU
    )

async def show_styles(update: Update, context: ContextTypes.DEFAULT_TYPE):
    sample = "Amit 123"
    lines = ["🎨 *স্টাইলের নমুনা*\\n"]
    for name, mapping in STYLE_MAPS.items():
        lines.append(f"*{name}:* {apply_map(sample, mapping)}")
    for template, name in DECORATIONS:
        lines.append(f"*{name}:* {template.format(text=sample)}")
    await update.message.reply_text("\\n".join(lines), parse_mode="Markdown", reply_markup=MENU)

async def handle_button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message.text.strip()
    if msg == "✨ Style Text":
        context.user_data["waiting"] = "text"
        await update.message.reply_text("✍️ যে লেখাটি স্টাইল করতে চান সেটি পাঠান।")
    elif msg == "📤 Upload Font":
        context.user_data["waiting"] = "font"
        await update.message.reply_text("📎 .ttf অথবা .otf ফন্ট ফাইল পাঠান।")
    elif msg == "🎨 Text Styles":
        await show_styles(update, context)
    elif msg == "ℹ️ Help":
        await help_cmd(update, context)
    else:
        await handle_text(update, context)

async def handle_document(update: Update, context: ContextTypes.DEFAULT_TYPE):
    doc = update.message.document
    user_id = update.effective_user.id
    if context.user_data.get("waiting") != "font":
        await update.message.reply_text("ফন্ট আপলোডের জন্য 📤 Upload Font বাটন চাপুন।", reply_markup=MENU)
        return
    filename = (doc.file_name or "").lower()
    if not filename.endswith((".ttf", ".otf")):
        await update.message.reply_text("❌ শুধু .ttf বা .otf ফন্ট ফাইল পাঠান।")
        return
    if doc.file_size and doc.file_size > 15 * 1024 * 1024:
        await update.message.reply_text("❌ ফাইলটি ১৫ MB-এর কম হতে হবে।")
        return
    safe_ext = ".otf" if filename.endswith(".otf") else ".ttf"
    dest = FONT_DIR / f"{user_id}{safe_ext}"
    tg_file = await doc.get_file()
    await tg_file.download_to_drive(custom_path=str(dest))
    context.user_data["waiting"] = "text"
    await update.message.reply_text(
        "✅ ফন্ট ফাইল আপলোড হয়েছে!\n\nএখন ✨ Style Text চাপুন এবং লেখা পাঠান।",
        reply_markup=MENU
    )

async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if not text:
        return
    if len(text) > 3500:
        await update.message.reply_text("❌ অনুগ্রহ করে ৩৫০০ অক্ষরের মধ্যে লেখা পাঠান।")
        return

    context.user_data["waiting"] = None
    results = ["✨ *আপনার স্টাইল করা টেক্সট* ✨\\n"]
    for name, mapping in STYLE_MAPS.items():
        styled = apply_map(text, mapping)
        results.append(f"*{name}:*\\n`{styled}`")
    for template, name in DECORATIONS:
        results.append(f"*{name}:*\\n`{template.format(text=text)}`")

    # Send separate messages to keep Telegram message length safe and easy to copy.
    await update.message.reply_text("✨ আপনার লেখার স্টাইল তৈরি হচ্ছে...", reply_markup=MENU)
    for item in results:
        await update.message.reply_text(item, parse_mode="Markdown")

def main():
    if not BOT_TOKEN or BOT_TOKEN == "PASTE_YOUR_BOT_TOKEN_HERE":
        print("Please add your Telegram bot token to BOT_TOKEN in bot.py")
        return
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(MessageHandler(filters.Document.ALL, handle_document))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_button))
    print("Text Style Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
