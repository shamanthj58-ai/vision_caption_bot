import random
from transformers import BlipProcessor, BlipForConditionalGeneration
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
from PIL import Image

BOT_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"

processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        " Hi! I'm your Image Captioning Bot.\n\n"
        "Use these commands:\n"
        "/image — Upload an image and I’ll describe it\n"
        "/help — Show this help message"
    )

async def help(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        " *How to Use*\n\n"
        " Send an image with caption `/image`\n"
        " I'll reply with a caption and 3 tags.\n\n"
        "Commands:\n"
        "/image — Describe an image\n"
        "/help — Show help",
        parse_mode="Markdown"
    )

async def handle_image(update: Update, context: ContextTypes.DEFAULT_TYPE):
    photo = await update.message.photo[-1].get_file()
    image_path = "temp.jpg"
    await photo.download_to_drive(image_path)

    image = Image.open(image_path)
    inputs = processor(image, return_tensors="pt")
    out = model.generate(**inputs, max_length=40)
    caption = processor.decode(out[0], skip_special_tokens=True)

    words = [w for w in caption.split() if len(w) > 3]
    tags = random.sample(words, min(3, len(words))) if words else ["image", "photo", "scene"]

    await update.message.reply_text(f" *Caption:* {caption}\n *Tags:* {', '.join(tags)}", parse_mode="Markdown")

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help))
    app.add_handler(MessageHandler(filters.PHOTO, handle_image))
    print(" Bot running...")
    app.run_polling()

if __name__ == "__main__":
    main()
