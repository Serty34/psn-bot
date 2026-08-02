import telebot
from psnawp_api import PSNAWP

# توكن البوت وكود الـ NPSSO الخاص بك
TELEGRAM_BOT_TOKEN = "8755531840:AAGSPauE6V4mHMVySZ7I9QiSV7z-FMrf9Rw"
NPSSO_TOKEN = "VWUd4rzSqSkHBCwVCAzzYHxA7XjqX3lrZIPTzzzIx0GpbGyqrd43yCPNWFyltYzx"

bot = telebot.TeleBot(TELEGRAM_BOT_TOKEN)
psn = PSNAWP(NPSSO_TOKEN)


@bot.message_handler(commands=["start", "p"])
def check_psn_account(message):
    try:
        args = message.text.split()
        if len(args) < 2 and message.text.startswith("/p"):
            bot.reply_to(
                message,
                "⚠️ يرجى كتابة الآيدي بعد الأمر، مثال:\n`/p PWMM`",
                parse_mode="Markdown",
            )
            return

        if message.text.startswith("/start"):
            bot.reply_to(
                message,
                "أهلاً بك! أرسل الأمر بالطريقة التالية للبحث عن حساب:\n`/p OnlineID`",
                parse_mode="Markdown",
            )
            return

        online_id = args[1]
        msg = bot.reply_to(
            message,
            f"🔍 جاري جلب معلومات الحساب: `{online_id}` ...",
            parse_mode="Markdown",
        )

        # جلب البيانات من شبكة سوني
        user = psn.user(online_id=online_id)
        account_id = user.account_id
        profile = user.profile()
        avatar_url = profile.get("avatarUrls", [{}])[0].get("avatarUrl", "")

        # جلب التروفيز
        trophies = user.trophy_summary()
        level = trophies.level
        progress = trophies.progress
        counts = trophies.earned_trophies

        caption = f"""
👤 **الايـدي :** `{online_id}`
🆔 **ايـدي الحساب :**
`{account_id}`

🏆 **المستوى :** {level} | {progress}%
🥇 **بلاتينيوم :** {counts.platinum}
🥇 **ذهبي :** {counts.gold}
🥈 **فضي :** {counts.silver}
🥉 **برونزي :** {counts.bronze}
🎯 **التروفيز الكلي :** {trophies.earned_trophies.sum()}
"""

        if avatar_url:
            bot.send_photo(
                message.chat.id, avatar_url, caption=caption, parse_mode="Markdown"
            )
            bot.delete_message(message.chat.id, msg.message_id)
        else:
            bot.edit_message_text(
                caption, message.chat.id, msg.message_id, parse_mode="Markdown"
            )

    except Exception as e:
        bot.reply_to(
            message, f"❌ حدث خطأ أو لم يتم العثور على الحساب!\nالتفاصيل: {str(e)}"
        )


print("🤖 البوت يعمل الان...")
bot.infinity_polling()