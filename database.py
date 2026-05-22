import sqlite3
import os

# Veritabanının 'data' klasörü içinde oluşturulmasını sağlıyoruz
DB_PATH = os.path.join("data", "bloom.db")

def init_db():
    # Eğer data klasörü yoksa otomatik oluşturur
    os.makedirs("data", exist_ok=True)
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Grupların kurulum bilgilerini tutan tablo
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS gruplar (
            grup_id INTEGER PRIMARY KEY,
            grup_adi TEXT,
            onay_grup_id INTEGER,
            kurulum_tamam INTEGER DEFAULT 0
        )
    ''')
    
    conn.commit()
    conn.close()

def grup_ekle_veya_guncelle(grup_id, grup_adi, onay_grup_id=None, tamam=0):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO gruplar (grup_id, grup_adi, onay_grup_id, kurulum_tamam)
        VALUES (?, ?, ?, ?)
        ON CONFLICT(grup_id) DO UPDATE SET
            grup_adi=excluded.grup_adi,
            onay_grup_id=COALESCE(excluded.onay_grup_id, gruplar.onay_grup_id),
            kurulum_tamam=excluded.kurulum_tamam
    ''', (grup_id, grup_adi, onay_grup_id, tamam))
    conn.commit()
    conn.close()

def aktif_gruplari_getir():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('SELECT grup_id, grup_adi FROM gruplar WHERE kurulum_tamam = 1')
    grup_listesi = cursor.fetchall()
    conn.close()
    return grup_listesi

def onay_grubu_getir(grup_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('SELECT onay_grup_id FROM gruplar WHERE grup_id = ?', (grup_id,))
    res = cursor.fetchone()
    conn.close()
    return res[0] if res else None