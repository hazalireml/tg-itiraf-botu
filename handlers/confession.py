import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
import database

user_states = {}

def register_confession_handlers(bot):

    # =========================
    # GRUPTA /itiraf YAZILIRSA
    # =========================

    @bot.message_handler(commands=['itiraf'])
    def handle_group_itiraf_command(message):

        if message.chat.type in ['group', 'supergroup']:

            user_name = message.from_user.first_name

            try:
                bot.delete_message(message.chat.id, message.message_id)
            except Exception:
                pass

            bot.send_message(
                message.chat.id,

                f"🤫 <b>Şşşt {user_name}...</b>\n\n"

                f"İtiraflar herkesin içinde paylaşılmaz. 🌙\n"
                f"Bana özelden yazarak tamamen anonim şekilde gönderebilirsin. ✨",

                parse_mode="HTML"
            )



    # =========================
    # KULLANICI PANELİ
    # =========================

    @bot.callback_query_handler(func=lambda call: call.data == "menu_user")
    def user_panel(call):

        metin = (
            "🪽 <b>Bloom Kullanıcı Paneli</b>\n\n"

            "━━━━━━━━━━━━━━\n\n"

            "💌 Tamamen anonim şekilde itiraf gönderebilirsin.\n"
            "🛡️ Tüm itiraflar yönetici onayından geçer.\n"
            "🌸 Kimliğin tamamen gizli tutulur.\n\n"


            "━━━━━━━━━━━━━━\n\n"


            "👇 Devam etmek için aşağıdaki butonu kullan:"
        )

        markup = InlineKeyboardMarkup()

        markup.add(
            InlineKeyboardButton(
                "✍️ İtiraf Gönder",
                callback_data="itiraf_et"
            )
        )

        markup.add(
            InlineKeyboardButton(
                "⬅️ Ana Menü",
                callback_data="back_to_main"
            )
        )

        bot.edit_message_text(
            metin,
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            reply_markup=markup,
            parse_mode="HTML"
        )



    # =========================
    # ANA MENÜYE DÖN
    # =========================

    @bot.callback_query_handler(func=lambda call: call.data == "back_to_main")
    def back_to_main(call):

        user_name = call.from_user.first_name
        bot_username = bot.get_me().username

        markup = InlineKeyboardMarkup(row_width=2)

        btn_user = InlineKeyboardButton(
            "🪽 Kullanıcı Paneli",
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

        bot.edit_message_text(
            karamlama_metni,
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            reply_markup=markup,
            parse_mode="HTML"
        )



    # =========================
    # AKTİF GRUPLARI LİSTELE
    # =========================

    @bot.callback_query_handler(func=lambda call: call.data == "itiraf_et")
    def list_user_groups(call):

        user_id = call.from_user.id
        aktif_gruplar = database.aktif_gruplari_getir()

        markup = InlineKeyboardMarkup()
        bulunan_grup_sayisi = 0

        for g_id, g_adi in aktif_gruplar:

            try:
                member = bot.get_chat_member(g_id, user_id)

        # kullanıcı gerçekten grupta mı?
                if member.status in ("creator", "administrator", "member"):
                    chat_info = bot.get_chat(g_id)
                    grup_gercek_adi = chat_info.title

            # daha NET UI
                    markup.add(InlineKeyboardButton(f"🏰 {grup_gercek_adi}", callback_data=f"g_{g_id}"))
                    bulunan_grup_sayisi += 1
            except Exception:
                continue

    

        if bulunan_grup_sayisi > 0:
            markup.add(
            InlineKeyboardButton(
                "⬅️ Geri Dön",
                callback_data="menu_user"
            )
        )
            bot.edit_message_text(
                "🌸 <b>İtiraf Gönderilecek Grup</b>\n\n"
                "👇 İtiraf paylaşmak istediğin grubu seç:",

                chat_id=call.message.chat.id,
                message_id=call.message.message_id,
                reply_markup=markup,
                parse_mode="HTML"
            )

        else:

            bot.edit_message_text(
                "❌ Aktif itiraf sistemi bulunan ortak bir grup bulamadım.",

                chat_id=call.message.chat.id,
                message_id=call.message.message_id,
                reply_markup=markup,
                parse_mode="HTML"
            )



    # =========================
    # İTİRAF METNİNİ AL
    # =========================

    @bot.callback_query_handler(func=lambda call: call.data.startswith("g_"))
    def get_itiraf_text(call):
        grup_id = int(call.data.replace("g_", ""))

        user_states[call.from_user.id] = {
        "target_group": grup_id
    }

        bot.edit_message_text(
        "💌 <b>Grup Seçildi</b>\n\n"
        "🕊️ Şimdi itirafını yaz ve gönder.",

        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        parse_mode="HTML"
    )



    # =========================
    # İTİRAFI ONAY GRUBUNA GÖNDER
    # =========================

    @bot.message_handler(
        func=lambda message:
        message.chat.type == 'private'
        and message.from_user.id in user_states
        and "target_group" in user_states[message.from_user.id]
    )

    def forward_to_approval(message):

        user_id = message.from_user.id
        grup_id = user_states[user_id]["target_group"]
        itiraf_metni = message.text

        first_name = message.from_user.first_name
        username = f"@{message.from_user.username}" if message.from_user.username else "Yok"

        onay_grup_id = database.onay_grubu_getir(grup_id)

        if onay_grup_id:

            markup = InlineKeyboardMarkup()

            markup.add(
                InlineKeyboardButton(
                    "✅ Onayla",
                    callback_data=f"ap_{grup_id}"
                ),

                InlineKeyboardButton(
                    "❌ Reddet",
                    callback_data="ap_red"
                )
            )

            onay_mesaji = (
                f"📥 <b>Yeni İtiraf İncelemesi</b>\n\n"

                f"👤 Kullanıcı: {first_name}\n"
                f"🏷️ Username: {username}\n"
                f"🆔 ID: <code>{user_id}</code>\n\n"

                f"💌 <b>İtiraf:</b>\n"
                f"<i>{itiraf_metni}</i>"
            )

            bot.send_message(
                onay_grup_id,
                onay_mesaji,
                reply_markup=markup,
                parse_mode="HTML"
            )

            bot.send_message(
                message.chat.id,

                "✨ <b>İtirafın başarıyla gönderildi!</b>\n\n"
                "🛡️ Şimdi onay bekleniyor.",

                parse_mode="HTML"
            )

        else:

            bot.send_message(
                message.chat.id,
                "❌ Bir hata oluştu.",
                parse_mode="HTML"
            )

        del user_states[user_id]



    # =========================
    # ONAY / RED SİSTEMİ
    # =========================

    @bot.callback_query_handler(func=lambda call: call.data.startswith("ap_"))
    def handle_approval(call):

        action = call.data.split("_")[1]

        if action == "red":

            bot.edit_message_text(
                f"❌ <b>İtiraf Reddedildi</b>\n\n{call.message.text}",

                chat_id=call.message.chat.id,
                message_id=call.message.message_id,
                reply_markup=None,
                parse_mode="HTML"
            )

        else:

            target_grup_id = int(action)

            try:
                itiraf_icerigi = call.message.text.split("İtiraf:\n", 1)[1]

            except:
                itiraf_icerigi = call.message.text

            itiraf_sablonu = (
                f"╭━━━━━━━❀━━━━━━━╮\n"
                f"💌 <b> YENİ ANONİM İTİRAF 💌</b>\n"
                f"╰━━━━━━━❀━━━━━━━╯\n\n"

                f"━━━━━━━━━━━━━━\n\n"

                f"🕊️ <i>{itiraf_icerigi}</i>\n\n"

                f"━━━━━━━━━━━━━━\n\n"

                f"🌸 Anonim paylaşım sistemi aktif.\n"
                f"✨ Sen de bana özelden yazarak itirafını gönderebilirsin."
            )

            bot.send_message(
                target_grup_id,
                itiraf_sablonu,
                parse_mode="HTML"
            )

            bot.edit_message_text(
                f"✅ <b>İtiraf Onaylandı</b>\n\n{call.message.text}",

                chat_id=call.message.chat.id,
                message_id=call.message.message_id,
                reply_markup=None,
                parse_mode="HTML"
            )