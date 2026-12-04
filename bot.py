import os
import re
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

BOT_TOKEN = os.getenv("BOT_TOKEN")
GUIDE_URL = os.getenv("GUIDE_URL", "https://diskwala.instaloop.in/earn-money-from-diskwala/")
REFERRAL_LINK = os.getenv("REFERRAL_LINK", "https://diskwala.com/")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📖 Earning Guide Padhein", url=GUIDE_URL)],
        [InlineKeyboardButton("🚀 Diskwala Join Karein", url=REFERRAL_LINK)],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    welcome_text = (
        "Namaste! 👋\n\n"
        "Yeh bot **Diskwala** earning guide aur link sharing mein aapki madad karta hai.\n\n"
        "**Available Commands:**\n"
        "/start - Bot shuru karein\n"
        "/guide - Earning guide link dekhein\n"
        "/link - Joining / referral link lein\n\n"
        "Koi bhi `diskwala` link bhejein, main use clean format mein convert kar dunga."
    )
    await update.message.reply_text(welcome_text, reply_markup=reply_markup, parse_mode="Markdown")


async def guide(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"📘 Diskwala Earning Guide:\n{GUIDE_URL}",
        disable_web_page_preview=False
    )


async def link(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"🔗 Diskwala Link:\n{REFERRAL_LINK}"
    )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text or ""
    urls = re.findall(r"https?://\S+", text)

    diskwala_urls = [u for u in urls if "diskwala" in u.lower()]
    if not diskwala_urls:
        await update.message.reply_text(
            "Kripya koi valid Diskwala URL bhejein ya /guide command use karein."
        )
        return

    formatted_links = "\n".join([f"• {u}" for u in diskwala_urls])
    await update.message.reply_text(
        f"✅ **Processed Diskwala Link(s):**\n\n{formatted_links}\n\n"
        f"💡 Tip: Guide ke liye /guide type karein.",
        parse_mode="Markdown"
    )


if __name__ == "__main__":
    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN environment variable set nahi hai!")

    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("guide", guide))
    app.add_handler(CommandHandler("link", link))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("Bot chal raha hai...")
    app.run_polling()
