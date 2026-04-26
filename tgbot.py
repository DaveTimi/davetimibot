import os import logging from telegram 
import Update, InlineKeyboardButton, 
InlineKeyboardMarkup from telegram.ext 
import ApplicationBuilder, CommandHandler, 
CallbackQueryHandler, MessageHandler, 
filters, ContextTypes logging.basicConfig(
    format='%(asctime)s - %(name)s - 
    %(levelname)s - %(message)s',
    level=logging.INFO ) TOKEN = 
os.getenv("8706939355:AAEmpiTRIx3-lwD4mZ0vRPndRXRCMEjUthI") 
async def start(update: Update, context: 
ContextTypes.DEFAULT_TYPE):
    keyboard = [ [InlineKeyboardButton("💰 
        Price List", 
        callback_data='price')], 
        [InlineKeyboardButton("📞 Contact 
        Me", callback_data='contact')], 
        [InlineKeyboardButton("💼 
        Portfolio", 
        callback_data='work')], 
        [InlineKeyboardButton("😂 Dev 
        Joke", callback_data='joke')]
    ] reply_markup = 
    InlineKeyboardMarkup(keyboard) await 
    update.message.reply_text(
        "Welcome to *Dave Timi Tech Bot* 
        👋\n\nI build websites, bots, and 
        systems that make money.\nWhat do 
        you need today?", 
        reply_markup=reply_markup, 
        parse_mode='Markdown'
    ) async def button_click(update: 
Update, context: 
ContextTypes.DEFAULT_TYPE):
    query = update.callback_query await 
    query.answer()
    
    if query.data == 'price': text = ( "💰 
            *Dave Timi Tech Pricing*\n\n" 
            "▫️ Landing Page: ₦50,000\n" "▫️ 
            Business Website: ₦120,000\n" 
            "▫️ E-commerce Store: 
            ₦250,000+\n" "▫️ Custom 
            Telegram Bot: ₦40,000\n\n" 
            "_50% upfront to start. 
            Delivery in 3-7 days._"
        ) elif query.data == 'contact': 
        text = (
            "📞 *Contact Dave Timi*\n\n" 
            "WhatsApp: 
            https://wa.me/2349136704492\n" 
            "Email: 
            davetimidave1@gmail.com\n\n" 
            "Send me your project details. 
            I reply within 2 hours 9am-9pm 
            WAT."
        ) elif query.data == 'work': text 
        = (
            "💼 *Recent Projects*\n\n" "1. 
            davetimitech.com\n" "2. Client 
            WhatsApp Shop Bot\n" "3. 
            School Result Portal\n\n" 
            "Want something similar? Tap 
            📞 Contact Me"
        ) elif query.data == 'joke': text 
        = "Why do programmers hate 
        nature?\n\nIt has too many bugs 
        🐛\n\nTap /start to go back"
    
    await query.edit_message_text(text, 
    parse_mode='Markdown')
async def echo(update: Update, context: 
ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text( f"You 
        said: 
        *{update.message.text}*\n\nTap 
        /start to see my services 👆", 
        parse_mode='Markdown'
    ) def main(): app = 
    ApplicationBuilder().token(TOKEN).build() 
    app.add_handler(CommandHandler("start", 
    start)) 
    app.add_handler(CallbackQueryHandler(button_click)) 
    app.add_handler(MessageHandler(filters.TEXT 
    & ~filters.COMMAND, echo)) print("Dave 
    Timi Tech Bot running... Press CTRL+C 
    to stop") app.run_polling()
if __name__ == '__main__':
    main()

