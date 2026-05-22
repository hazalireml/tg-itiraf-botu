import telebot
import config
import database

# Handlers (İşleyicileri) içe aktarıyoruz
from handlers.start import register_start_handlers
from handlers.admin import register_admin_handlers
from handlers.confession import register_confession_handlers 

# Botu config dosyasındaki token ile başlatıyoruz
bot = telebot.TeleBot(config.TOKEN)

# Veritabanını kontrol et/oluştur
database.init_db()

# Parçaladığımız handler dosyalarını bota kaydediyoruz
register_start_handlers(bot)
register_admin_handlers(bot)
register_confession_handlers(bot)

if __name__ == "__main__":
    print("🔥 Bloom Bot Aktif...")
    bot.infinity_polling()