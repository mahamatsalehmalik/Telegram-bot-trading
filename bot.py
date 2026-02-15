from telegram import Update
from telegram.ext import Updater, CommandHandler, CallbackContext

# 🔑 Mets ton token ici
TOKEN = "8279138705:AAENnaNH5huMnHx_l8WtzlpEXU9G25BSexM"

def start(update: Update, context: CallbackContext):
    update.message.reply_text("Bot actif ! Envoie /signal pour publier tes signaux.")

def signal(update: Update, context: CallbackContext):
    try:
        # Exemple de commande : /signal EURUSD 5M BUY 14:30
        pair = context.args[0]
        expiry = context.args[1]
        action = context.args[2]
        time_entry = context.args[3]

        message = f"📊 {pair}\n⏰ Expiration : {expiry}\n🕒 Entry : {time_entry}\n{'🟢 BUY' if action.upper()=='BUY' else '🔴 SELL'}"
        update.message.reply_text(message)
    except:
        update.message.reply_text("Erreur ! Utilise la commande : /signal EURUSD 5M BUY 14:30")

def main():
    updater = Updater(TOKEN)
    dp = updater.dispatcher
    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CommandHandler("signal", signal))
    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
