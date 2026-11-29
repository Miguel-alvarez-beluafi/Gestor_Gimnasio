import sqlite3

DB_NAME="data/cibergimnasio.db"

def conectar():
    con=sqlite3.connect(DB_NAME)
    con.execute("PRAGMA foreign_keys = ON")
    return con

def crear_tablas():
    con=conectar()

    cursor=con.cursor()

    try:
        print("Comprobando tablas")
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            apellido TEXT,
            telefono INTEGER,
            direccion TEXT,
            correo TEXT,
            edad INTEGER,
            estatura REAL,
            genero TEXT,
            observaciones TEXT
        );
        """)

        cursor.execute("""
        
        CREATE TABLE IF NOT EXISTS ejercicios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL UNIQUE
        );
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS familia (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL UNIQUE
        );
        """)
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS fam_eje (
            id_ejercicio INTEGER NOT NULL REFERENCES ejercicios(id),
            id_familia INTEGER NOT NULL REFERENCES familia(id)
        );
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS series (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            id_ejercicio INTEGER NOT NULL REFERENCES ejercicios(id),
            id_usuario INTEGER NOT NULL REFERENCES usuarios(id) ON DELETE CASCADE,
            peso REAL,
            repeticiones INTEGER,
            fecha TEXT NOT NULL
        );
        """)
        con.commit()
        print("Comprobación de tablas completada")
    except sqlite3.Error as e:
        print(e)
        con.rollback()

    con.close()
