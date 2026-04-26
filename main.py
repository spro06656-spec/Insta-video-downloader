import telebot
import requests

# 1. SOZLAMALAR
BOT_TOKEN = '8703201945:AAErDzvXHPdHCxZLUD0dmLEmmb582IKg3tk'
RAPIDAPI_KEY = '38c92c23fdmsh14e9a0a0f08ecb1p1a519djsn2979228e2474'
RAPIDAPI_HOST = 'instagram120.p.rapidapi.com'

bot = telebot.TeleBot(BOT_TOKEN)

# 2. RAPIDAPI ORQALI VIDEO LINKINI OLISH FUNKSIYASI
def get_download_url(url):
    # Rasmda ko'rsatilgan API endpoint manziliga moslashtirildi
    api_url = f"https://{RAPIDAPI_HOST}/api/instagram/posts"
    
    # Instagram linkidan post ID sini olish yoki formatlash (oddiy link yuboriladi)
    querystring = {"url": url}
    
    headers = {
        "x-rapidapi-key": RAPIDAPI_KEY,
        "x-rapidapi-host": RAPIDAPI_HOST
    }
    
    try:
        response = requests.get(api_url, headers=headers, params=querystring)
        if response.status_code == 200:
            data = response.json()
            # API javobidan video linkini olish (odatda 'data' yoki 'links' ichida bo'ladi)
            # Bu qism API'ning aniq javob formatiga qarab biroz o'zgarishi mumkin
            return data.get('data', {}).get('video_url') or data.get('url')
        return None
    except Exception as e:
        print(f"Xato yuz berdi: {e}")
        return None

# 3. BOT BUYRUQLARI
@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Salom! Instagram linkini yuboring, men uni yuklab beraman. 🚀")

@bot.message_handler(func=lambda message: 'instagram.com' in message.text)
def handle_instagram_link(message):
    url = message.text
    wait_msg = bot.reply_to(message, "Yuklanmoqda, iltimos kuting... ⏳")
    
    video_url = get_download_url(url)
    
    if video_url:
        try:
            bot.delete_message(message.chat.id, wait_msg.message_id)
            bot.send_video(message.chat.id, video_url, caption="Muvaffaqiyatli yuklandi! ✅")
        except Exception:
            bot.edit_message_text("Video linki topildi, lekin Telegramga yuklashda xato bo'ldi. ❌", 
                                  message.chat.id, wait_msg.message_id)
    else:
        bot.edit_message_text("Kechirasiz, videoni yuklab bo'lmadi. Linkni tekshiring yoki API limitini ko'ring. ❌", 
                              message.chat.id, wait_msg.message_id)

# 4. BOTNI ISHGA TUSHIRISH
print("Bot ishlamoqda...")
bot.infinity_polling()
