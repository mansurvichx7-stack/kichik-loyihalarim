from sqlite3 import connect

c = connect("kitoblar.db")
cursor = c.cursor()


# ----------- JADVALLARNI YARATISH -----------
def jadvallarni_yaratish():

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS foydalanuvchilar(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        tg_id INTEGER UNIQUE,
        telefon_raqami TEXT,
        username TEXT,
        ism TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS kategoriyalar(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nomi TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS kitoblar(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nomi TEXT,
        tavsif TEXT,
        narx INTEGER,
        rasm TEXT,
        kategoriya_id INTEGER
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS savat(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        tg_id INTEGER,
        kitob_id INTEGER,
        soni INTEGER DEFAULT 1
    )
    """)

    c.commit()


# ----------- FOYDALANUVCHI QO‘SHISH -----------
def add_user(tg_id, username, ism, telefon=None):

    cursor.execute("""
    INSERT OR IGNORE INTO foydalanuvchilar(tg_id, username, ism, telefon_raqami)
    VALUES(?,?,?,?)
    """, (tg_id, username, ism, telefon))

    c.commit()


# ----------- FOYDALANUVCHI OLISH -----------
def get_user(tg_id):

    cursor.execute("""
    SELECT * FROM foydalanuvchilar WHERE tg_id=?
    """, (tg_id,))

    return cursor.fetchone()


# ----------- KATEGORIYA QO‘SHISH -----------
def add_category(nomi):

    cursor.execute("""
    INSERT INTO kategoriyalar(nomi)
    VALUES(?)
    """, (nomi,))

    c.commit()


# ----------- KATEGORIYALARNI OLISH -----------
def get_categories():

    cursor.execute("""
    SELECT * FROM kategoriyalar
    """)

    return cursor.fetchall()


# ----------- KITOB QO‘SHISH -----------
def add_book(nomi, tavsif, narx, rasm, kategoriya_id):

    cursor.execute("""
    INSERT INTO kitoblar(nomi, tavsif, narx, rasm, kategoriya_id)
    VALUES(?,?,?,?,?)
    """, (nomi, tavsif, narx, rasm, kategoriya_id))

    c.commit()


# ----------- KITOBLARNI OLISH -----------
def get_books(kategoriya_id):

    cursor.execute("""
    SELECT * FROM kitoblar WHERE kategoriya_id=?
    """, (kategoriya_id,))

    return cursor.fetchall()


# ----------- BITTA KITOBNI OLISH -----------
def get_book(book_id):

    cursor.execute("""
    SELECT * FROM kitoblar WHERE id=?
    """, (book_id,))

    return cursor.fetchone()


# ----------- SAVATGA QO‘SHISH -----------
def add_to_cart(tg_id, kitob_id):
    cursor.execute("""
    SELECT id, soni FROM savat
    WHERE tg_id=? AND kitob_id=?
    """, (tg_id, kitob_id))

    mavjud = cursor.fetchone()

    if mavjud:
        cursor.execute("""
        UPDATE savat
        SET soni = soni + 1
        WHERE tg_id=? AND kitob_id=?
        """, (tg_id, kitob_id))
    else:
        cursor.execute("""
        INSERT INTO savat(tg_id, kitob_id, soni)
        VALUES(?,?,?)
        """, (tg_id, kitob_id, 1))

    c.commit()


# ----------- SAVATNI KO‘RISH -----------
def get_cart(tg_id):
    cursor.execute("""
    SELECT savat.id, kitoblar.nomi, kitoblar.narx, savat.soni, kitoblar.rasm
    FROM savat
    JOIN kitoblar ON savat.kitob_id = kitoblar.id
    WHERE savat.tg_id=?
    """, (tg_id,))

    return cursor.fetchall()


# ----------- SAVATDAN BITTA MAHSULOTNI O‘CHIRISH -----------
def remove_from_cart(cart_id):
    cursor.execute("""
    DELETE FROM savat WHERE id=?
    """, (cart_id,))

    c.commit()


# ----------- SAVATNI TOZALASH -----------
def clear_cart(tg_id):
    cursor.execute("""
    DELETE FROM savat WHERE tg_id=?
    """, (tg_id,))

    c.commit()


# ----------- SAVAT UMUMIY NARXI -----------
def get_cart_total(tg_id):
    cursor.execute("""
    SELECT SUM(kitoblar.narx * savat.soni)
    FROM savat
    JOIN kitoblar ON savat.kitob_id = kitoblar.id
    WHERE savat.tg_id=?
    """, (tg_id,))

    jami = cursor.fetchone()[0]
    return jami if jami else 0


# ----------- REKLAMA UCHUN BARCHA FOYDALANUVCHILARNI OLISH -----------
def AdsUsers():
    cursor.execute("SELECT tg_id FROM foydalanuvchilar")
    return cursor.fetchall()
