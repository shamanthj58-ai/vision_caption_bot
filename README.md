#  Vision Captioning Telegram Bot

##  Goal
A lightweight GenAI Telegram bot that describes uploaded images using an open-source vision model.

---

## ⚙️ How It Works
1. User sends an image to the Telegram bot.
2. Bot uses **Salesforce BLIP** model to generate a short caption.
3. Bot replies with:
   - 🖋️ Caption text  
   - 🏷️ Three tags/keywords

---

## 🧩 Commands
| Command | Description |
|----------|--------------|
| `/image` | Upload an image for description |
| `/help`  | Show help instructions |

---

## 🧰 Tech Stack
- **Bot Framework:** `python-telegram-bot`
- **Vision Model:** `Salesforce/blip-image-captioning-base`
- **Language:** Python 3.10+

---

##  Run Locally
1. Install dependencies  
   ```bash
   pip install -r requirements.txt
   ```
2. Set your Telegram Bot Token in `app.py`  
   ```python
   BOT_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"
   ```
3. Run  
   ```bash
   python app.py
   ```
4. Open your bot on Telegram and send `/image` with a photo.

---

##  Example Interaction
**User:** `/image` *(uploads photo)*  
**Bot:**  
Caption: “A small brown dog running on the beach.”  
 Tags: dog, running, beach
