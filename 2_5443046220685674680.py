import os
import requests
import telebot
from telebot.types import Message

token = "8341911419:AAE2mFcxw12hipaB2wtpfWL71w8SRCeJ1ww" 
bot = telebot.TeleBot(token)

def upload_to_tmpweb(file_path: str) -> str:
    url = "https://tmpweb.net/"
    
    try:
        with open(file_path, 'rb') as f:
            files = {'website': f}
            response = requests.post(url, files=files)
        
        if response.status_code == 200:
            if response.text.startswith('http'):
                return response.text.strip()
            else:
                return f"https://tmpweb.net/{os.path.basename(file_path).replace('.', '_')}/"
        else:
            return f"ماكدرت ارفعة حاول مرة ثانية {response.status_code}"
    
    except Exception as e:
        return f"ماحصلت رد ❌"

@bot.message_handler(content_types=['document'])
def handle_document(message: Message):
    if not message.document.file_name.endswith('.html'):
        bot.reply_to(message, "❌ أرسل ملف HTML فقط (مثل index.html)")
        return
    
    msg = bot.reply_to(message, "اصبر... ")
    
    try:
        file_info = bot.get_file(message.document.file_id)
        downloaded_file = bot.download_file(file_info.file_path)
        
        file_path = f"temp_{message.document.file_name}"
        with open(file_path, 'wb') as f:
            f.write(downloaded_file)
        
        bot.edit_message_text("انتظر... ", 
                             message.chat.id, msg.message_id)
        
        result_url = upload_to_tmpweb(file_path)
        
        os.remove(file_path)
        
        if result_url.startswith('http'):
            bot.edit_message_text(f"✅ تم الرفع بنجاح!\n\n😧لرابط:\n{result_url}", 
                                 message.chat.id, msg.message_id)
        else:
            bot.edit_message_text(result_url, message.chat.id, msg.message_id)
    
    except Exception as e:
        bot.edit_message_text(f"صار خطأ  {str(e)}", 
                             message.chat.id, msg.message_id)

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message: Message):
    welcome_text = """
👋🏻
— — — — — — — — — — — — — —
• هلا بيك حبي من خلال هذا البوت يمكنك رفع موقع برابط . 
• ارسل الملف الان . 
• @m_5_kk .
"""
    bot.reply_to(message, welcome_text, parse_mode='Markdown')

if __name__ == "__main__":
    print("Work")
    bot.polling()