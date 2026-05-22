# Bloom Confession Bot

Telegram grupları için geliştirilmiş, anonim itiraf ve editör onay sistemine sahip bir Telegram botudur. Kullanıcıların kimliklerini tamamen gizli tutarak güvenli bir şekilde itiraf göndermelerini sağlar.

## Özellikler
- Gelişmiş Anonimlik: Kullanıcı bilgileri ana grupta hiçbir şekilde görünmez.
- Editör Onay Mekanizması: Gelen itiraflar önce yöneticilerin bulunduğu özel onay grubuna düşer. Onaylanmayan içerikler yayınlanmaz.
- Dinamik Grup Listeleme: Kullanıcı bot üzerinden itiraf göndermek istediğinde, bot kullanıcının ve kendisinin ortak olduğu aktif grupları canlı olarak listeler.
- Canlı Veri Senkronizasyonu: Grup isimleri değişse bile veritabanından bağımsız olarak Telegram API üzerinden anlık çekilir.
## Kurulum ve Çalıştırma
Projenin çalışması için Python 3 ve gerekli kütüphanelerin yüklü olması gerekir:
```bash
pip install pyTelegramBotAPI python-dotenv
```
### Başlatma 
```
python bot.py
```
### Proje Yapısı
- bot.py: Botun ana giriş noktası ve başlatıcı dosyası.
- config.py: Çevre değişkenlerinin yüklendiği konfigürasyon dosyası.
- database.py: SQLite veritabanı işlemlerinin yönetim katmanı.
- handlers/: Bot komutlarının ve buton tetikleyicilerinin modüler yapısı.
### Yönetici Kurulumu
- Botu ana grubunuza ekleyip mesajları okuma ve silme yetkisiyle Yönetici yapın.
- Ana grupta /itiraf_kur komutunu çalıştırarak grubun ID'sini alın.
- Sadece editörlerin olacağı ayrı bir Onay Grubu oluşturun ve botu oraya da ekleyin.
- Onay grubunun içinden /onay_grubu_yap [Ana Grup ID] komutunu göndererek iki grubu birbirine bağlayın.
### Kullanım
- Kullanıcılar İçin: Botun DM kutusunda /start komutunu verdikten sonra kullanıcı panelinden ilgili grubu seçip tek bir mesajla itiraflarını gönderebilirler.

## Grup İçi Koruma:
Grup içerisinde ulu orta yazılan /itiraf komutları bot tarafından otomatik olarak silinir ve kullanıcı DM'e yönlendirilir.

