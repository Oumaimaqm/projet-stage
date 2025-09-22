import sqlite3, hashlib

DB = "app.db"

def connect():
    return sqlite3.connect(DB)

def init_db():
    conn = connect()
    c = conn.cursor()

    # Table utilisateurs
    c.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT,
        cin TEXT
    )
    """)

    # Table congés
    c.execute("""
    CREATE TABLE IF NOT EXISTS conges(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        type TEXT,
        nb_jours INTEGER,
        date_debut TEXT,
        date_fin TEXT,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )
    """)

    # admin par défaut
    pwd = hashlib.sha256("1234".encode()).hexdigest()
    c.execute("INSERT OR IGNORE INTO users(username,password,cin) VALUES(?,?,?)",
              ("admin", pwd, "CIN0000"))
    conn.commit()
    conn.close()

def add_user(username, password, cin):
    try:
        conn = connect()
        c = conn.cursor()
        c.execute("INSERT INTO users(username,password,cin) VALUES(?,?,?)",
                  (username, hashlib.sha256(password.encode()).hexdigest(), cin))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()

def check_user(username, password):
    conn = connect()
    c = conn.cursor()
    c.execute("SELECT id,password FROM users WHERE username=?", (username,))
    row = c.fetchone()
    conn.close()
    if not row:
        return None
    if row[1] == hashlib.sha256(password.encode()).hexdigest():
        return row[0]    # return user_id
    return None

def add_conge(user_id, type_c, nb_jours, date_debut, date_fin):
    conn = connect()
    c = conn.cursor()
    c.execute("""INSERT INTO conges(user_id,type,nb_jours,date_debut,date_fin)
                 VALUES(?,?,?,?,?)""",
              (user_id, type_c, nb_jours, date_debut, date_fin))
    conn.commit()
    conn.close()
