import os
import re
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

TOKEN = os.getenv("BOT_TOKEN", "YANGI_TOKENINGIZNI_SHU_YERGA_QOYING")

RASMLAR_FILE_ID = {
    1: "FILE_ID_1",
    2: "FILE_ID_2",
    3: "FILE_ID_3",
    4: "FILE_ID_4",
    5: "FILE_ID_5",
    6: "FILE_ID_6",
    7: "FILE_ID_7",
    8: "FILE_ID_8",
    9: "FILE_ID_9",
    10: "FILE_ID_10",
}

SOZ_RAQAMLAR = {
    "bir": 1, "ikki": 2, "uch": 3, "to'rt": 4, "tort": 4,
    "besh": 5, "olti": 6, "yetti": 7, "sakkiz": 8,
    "to'qqiz": 9, "toqqiz": 9, "o'n": 10, "on": 10,
}

KLAVIATURA = ReplyKeyboardMarkup(
    [
        ["1", "2", "3", "4", "5"],
        ["6", "7", "8", "9", "10"],
    ],
    resize_keyboard=True,
)


def raqam_aniqla(matn: str) -> int:
    kichik = matn.strip().lower()
    topilgan = re.findall(r"\b(?:10|[1-9])\b", kichik)
    if topilgan:
        return int(topilgan[0])

    for soz, raqam in SOZ_RAQAMLAR.items():
        if re.search(rf"\b{re.escape(soz)}\b", kichik):
            return raqam

    return 1


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Salom! Men Sanjar AI botman! 🤖\n"
        "Pastdagi tugmalardan birini bosing yoki 1 dan 10 gacha raqam yozing.",
        reply_markup=KLAVIATURA,
    )


async def message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return

    raw_text = update.message.text
    raqam = raqam_aniqla(raw_text)
    file_id = RASMLAR_FILE_ID.get(raqam, RASMLAR_FILE_ID.get(1))

    javob = (
        f"🖼 Rasm #{raqam}\n"
        "Nima yordam berishim mumkin? Hozir Sanjar onlayn emas.\n"
        "📞 Tel: 900687646\n"
        "✈️ Telegram: @qsch01\n"
        "📸 Instagram: https://www.instagram.com/skch.1.1?gwpx=bDRoNnF1a3dqdzQz\n\n"
        f"Siz yozgan xabar: {raw_text}"
    )

    if file_id and not file_id.startswith("FILE_ID_"):
        try:
            await update.message.reply_photo(
                photo=file_id,
                caption=javob,
                reply_markup=KLAVIATURA,
            )
            return
        except Exception:
            pass

    await update.message.reply_text(javob, reply_markup=KLAVIATURA)


app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, message))

print("Bot ishga tushdi!")
app.run_polling(drop_pending_updates=True)
