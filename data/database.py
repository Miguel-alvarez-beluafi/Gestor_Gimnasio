import sqlite3
from dataclasses import astuple

DB_NAME="data/cibergimnasio.db"

def conectar():
    con=sqlite3.connect(DB_NAME)
    con.row_factory = sqlite3.Row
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
            "nacimiento" TEXT,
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


def guardar_usuario(objeto):
    con=conectar()
    cursor=con.cursor()
    valores=list(objeto.values())
    try:
        cursor.execute("""
            INSERT INTO usuarios (nombre, apellido, telefono, direccion, correo, nacimiento, estatura, genero, observaciones)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,valores)
        con.commit()
        print("Usuario guardado")
        return cursor.lastrowid
    except sqlite3.Error as e:
        print(e)
        con.rollback()
    finally:
        con.close()
def actualizar_usuario(objeto):
    con=conectar()
    cursor=con.cursor()
    valores=list(objeto.values())
    try:
        cursor.execute("""
            UPDATE usuarios SET nombre=?, apellido=?, telefono=?, direccion=?, correo=?, nacimiento=?,estatura=?,genero=?,observaciones=?
            WHERE id=?
        """,valores)
        con.commit()
        print("Usuario actualizado")
    except sqlite3.Error as e:
        print(e)
        con.rollback()
    con.close()

def extraer_usuario(user_id):
    con=conectar()
    cursor=con.cursor()
    try:
        cursor.execute("SELECT * FROM usuarios WHERE id=?",[user_id])
        fila=cursor.fetchone()
        return fila
    except sqlite3.Error as e:
        print(e)
    finally:
        con.close()

def lista_usuarios(datos):
    con=conectar()
    cursor=con.cursor()

    consulta="SELECT nombre, id FROM usuarios"

    try:
        if len(datos)>0:
            consulta+=" WHERE"
            iteracion=0
            valores=[]
            for clave, valor in datos.items():
                consulta+=" "+clave+"=?"
                valores.append(valor)
                if iteracion==0 and len(datos)>1:
                    consulta+=" AND "
                iteracion+=1
            print(consulta)
            cursor.execute(consulta, valores)
        else:
            cursor.execute(consulta)
        return cursor.fetchall()
    except sqlite3.Error as e:
        print(e)
    finally:
        con.close()

def eliminar_usuario(id_usuario):
    con=conectar()
    cursor=con.cursor()

    try:
        print('Procediendo a eliminar al usuario con id '+id_usuario)
        cursor.execute("DELETE FROM usuarios WHERE id=?",[int(id_usuario)])
        con.commit()
    except sqlite3.Error as e:
        print(e)
    finally:
        con.close()