# =========================
# START.PY MODERN TASARIM
# =========================

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardRemove

def register_start_handlers(bot):

    @bot.message_handler(commands=['start'])
    def send_welcome(message):

        if message.chat.type == 'private':

            bot_username = bot.get_me().username
            user_name = message.from_user.first_name

            markup = InlineKeyboardMarkup(row_width=2)

            btn_user = InlineKeyboardButton(
                "🪽 Kullanıcı Komutları",
                callback_data="menu_user"
            )

            btn_admin = InlineKeyboardButton(
                "👑 Yönetici Merkezi",
                callback_data="menu_admin"
            )

            add_group_url = f"https://t.me/{bot_username}?startgroup=true&admin=post_messages+edit_messages+delete_messages+invite_users"

            btn_add_group = InlineKeyboardButton(
                "➕ Beni Gruba Ekle",
                url=add_group_url
            )

            btn_contact = InlineKeyboardButton(
                "💖 Destek & İletişim",
                url="https://t.me/heyzzil"
            )

            markup.add(btn_user, btn_admin)
            markup.add(btn_add_group)
            markup.add(btn_contact)

            temp_msg = bot.send_message(
                message.chat.id,
                "🪄",
                reply_markup=ReplyKeyboardRemove()
            )

            bot.delete_message(message.chat.id, temp_msg.message_id)

            karamlama_metni = (
                f"🌸 <b>Merhaba {user_name}!</b>\n\n"

                f"Ben <b>Bloom</b> ✨\n"
                f"Gizli itirafları, anonim mesajları ve büyülü dedikoduları güvenli şekilde yöneten sihirli topluluk botuyum.🪽\n\n"

                f"━━━━━━━━━━━━━━\n\n"

                f"💌 Tamamen anonim itiraf gönder.\n"
                f"🛡️ Yönetici onay sistemiyle güvenli paylaşım yap.\n"
                f"🌈 Topluluğunu daha eğlenceli hale getir.\n\n"

                
                f"━━━━━━━━━━━━━━\n\n"


                f"👇 Aşağıdaki menüden devam edebilirsin:"
            )

            bot.send_message(
                message.chat.id,
                karamlama_metni,
                reply_markup=markup,
                parse_mode="HTML"
            )