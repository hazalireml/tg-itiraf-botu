# =========================
# ADMIN.PY MODERN TASARIM
# =========================

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import database
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

def register_admin_handlers(bot):

    @bot.callback_query_handler(func=lambda call: call.data == "menu_admin")
    def admin_guide_callback(call):

        rehber_metni = (
            "👑 <b>Bloom Yönetici Merkezi</b>\n\n"

            "━━━━━━━━━━━━━━\n\n"

            "✨ Botu ana grubunuza yönetici olarak ekleyin.\n"
            "🛡️ Mesaj yönetme yetkilerini verdiğinizden emin olun.\n\n"

            "📌 Ana grubunuzda:\n"
            "<code>/itiraf_kur</code>\n"
            "komutunu gönderin.\n\n"

            "🔒 Ardından sadece yöneticilerin bulunduğu gizli bir onay grubu oluşturun.\n"
            "Bloom'u o gruba da ekleyin.\n\n"

            "🔗 Onay grubunda şu komutu kullanın:\n"
            "<code>/onay_grubu_yap GrupID</code>\n"

            "━━━━━━━━━━━━━━\n\n"

            "🌸 Kurulum tamamlandığında sistem otomatik aktif olur."
        )

        markup = InlineKeyboardMarkup()

        markup.add(
            InlineKeyboardButton(
                "⬅️ Ana Menü",
                callback_data="back_to_main"
            )
        )

        bot.edit_message_text(
            rehber_metni,
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            reply_markup=markup,
            parse_mode="HTML"
        )


    @bot.message_handler(commands=['itiraf_kur'])
    def setup_main_group(message):

        if message.chat.type in ['group', 'supergroup']:

            grup_id = message.chat.id
            grup_adi = message.chat.title

            database.grup_ekle_veya_guncelle(
                grup_id,
                grup_adi,
                tamam=0
            )

            bot.reply_to(
                message,

                f"✨ <b>Kurulum Başlatıldı!</b>\n\n"

                f"🏰 Grup: <b>{grup_adi}</b>\n"
                f"🆔 Grup ID:\n<code>{grup_id}</code>\n\n"

                f"🔒 Şimdi gizli onay grubunu oluştur.\n"
                f"Ardından o grubun içine şunu yaz:\n\n"

                f"<code>/onay_grubu_yap {grup_id}</code>",

                parse_mode="HTML"
            )
    @bot.message_handler(commands=['onay_grubu_yap'])
    def setup_approval_group(message):

        if message.chat.type in ['group', 'supergroup']:

            komut_parcalari = message.text.split()

        if len(komut_parcalari) < 2:

            bot.reply_to(
                message,
                "⚠️ Eksik Grup ID!\n\nÖrnek:\n/onay_grubu_yap -100xxxx",
                parse_mode="HTML"
            )
            return

        try:

            ana_grup_id = int(komut_parcalari[1])
            onay_grup_id = message.chat.id
            try:
                    chat_info = bot.get_chat(ana_grup_id)
                    grup_adi = chat_info.title
            except Exception:
                    grup_adi = "Sihirli Grup" # Bot gruptan atıldıysa veya erişemezse geçici isim

            database.grup_ekle_veya_guncelle(
                ana_grup_id,
                "Aktif Grup",
                onay_grup_id=onay_grup_id,
                tamam=1
            )

            bot.reply_to(
                message,
                "✅ <b>Onay grubu başarıyla bağlandı!</b>\n\n🌸 Sistem aktif.",
                parse_mode="HTML"
            )

        except Exception as e:

            bot.reply_to(
                message,
                f"❌ Hata:\n<code>{e}</code>",
                parse_mode="HTML"
            )