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
            id_familia INTEGER NOT NULL REFERENCES familia(id),
            PRIMARY KEY (id_ejercicio, id_familia)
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
        print("Comprobando familias")
        cursor.execute("""
            INSERT INTO familia (nombre) VALUES ('Tiro'), ('Empuje'), ('Piernas'),
            ('Pecho'), ('Espalda'), ('Bíceps'), ('Tríceps'), ('Hombros'), ('Glúteos'), ('Cuádriceps'), ('Femoral'), ('Gemelos')
            ON CONFLICT(nombre) DO NOTHING;
        """)
        cursor.execute("""
            INSERT INTO ejercicios (nombre) VALUES ('Press plano'), ('Press inclinado'),
            ('Press Declinado'),
            ('Press militar'), ('Cruce de poleas'), ('Pec-deck'), ('Elevación frontal'),
            ('Elevación lateral'),
            ('Vuelo de pájaro'), ('Face pull'), ('Extensión de tríceps'), ('Press grancés'),
            ('Patada de tríceps'),
            ('Curl martillo'), ('Curl inclinado'), ('Curl predicador'), ('Curl concentrado'),
            ('Jalón al pecho'), ('Dominadas'), ('Pull over'), ('Remo pendlay'), ('Remo en T'),
            ('Remo sentado'),
            ('Sentadilla'), ('Peso muerto'), ('Hip trust'), ('Sentadilla búlgara'), ('Abductor'),
            ('Aductor'), ('Jaca'), ('Prensa de piernas'),
            ('Extensión de cuádriceps'), ('Curl femoral'), ('Patada de burro')
            ON CONFLICT(nombre) DO NOTHING;
        """)
        cursor.execute("""
            INSERT INTO fam_eje (id_ejercicio, id_familia) VALUES
            -- EMPUJE + PECHO
            (1,2),(1,7),    -- Press plano
            (2,2),(2,7),    -- Press inclinado
            (3,2),(3,7),    -- Press declinado
            (5,2),(5,7),    -- Cruce de poleas
            (6,2),(6,7),    -- Pec-deck
            -- EMPUJE + HOMBROS
            (4,2),(4,11),   -- Press militar
            (7,2),(7,11),   -- Elevación frontal
            (8,2),(8,11),   -- Elevación lateral
            -- TIRO + HOMBROS (deltoides posterior)
            (9,1),(9,11),   -- Vuelo de pájaro
            (10,1),(10,11), -- Face pull
            -- EMPUJE + TRÍCEPS
            (11,2),(11,10), -- Extensión de tríceps
            (12,2),(12,10), -- Press francés
            (13,2),(13,10), -- Patada de tríceps
            -- TIRO + BÍCEPS
            (14,1),(14,9),  -- Curl martillo
            (15,1),(15,9),  -- Curl inclinado
            (16,1),(16,9),  -- Curl predicador
            (17,1),(17,9),  -- Curl concentrado
            -- TIRO + ESPALDA
            (18,1),(18,8),  -- Jalón al pecho
            (19,1),(19,8),  -- Dominadas
            (20,1),(20,8),  -- Pull over
            (21,1),(21,8),  -- Remo pendlay
            (22,1),(22,8),  -- Remo en T
            (23,1),(23,8),  -- Remo sentado
            -- PIERNAS + CUÁDRICEPS (los multiarticulares suman glúteo)
            (24,3),(24,13),(24,12),  -- Sentadilla
            (27,3),(27,13),(27,12),  -- Sentadilla búlgara
            (30,3),(30,13),          -- Jaca (hack)
            (31,3),(31,13),          -- Prensa de piernas
            (32,3),(32,13),          -- Extensión de cuádriceps
            -- PIERNAS + GLÚTEOS
            (26,3),(26,12), -- Hip thrust
            (28,3),(28,12), -- Abductor
            (34,3),(34,12), -- Patada de burro
            -- PIERNAS + FEMORAL (el peso muerto suma glúteo)
            (25,3),(25,14),(25,12), -- Peso muerto
            (33,3),(33,14),         -- Curl femoral
            -- PIERNAS sin familia muscular propia
            (29,3)                -- Aductor
            ON CONFLICT(id_ejercicio, id_familia) DO NOTHING;
        """)
        con.commit()
        print("Comprobación de tablas completada")
    except sqlite3.Error as e:
        print(e)
        con.rollback()

    con.close()

#DATOS DE USUARIOS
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


#EJERCICIOS
def extraer_familia():
    con=conectar()
    cursor=con.cursor()
    try:
        cursor.execute("SELECT * FROM familia")
        return cursor.fetchall()
    except sqlite3.Error as e:
        print(e)
    finally:
        con.close()

def extraer_ejercicio(familia):
    con=conectar()
    cursor=con.cursor()

    try:
        if familia =='Todas':
            cursor.execute("SELECT * FROM ejercicios")
            return cursor.fetchall()
        else:
            print('Buscando ejercicios que coincidan con '+familia)
            cursor.execute("""
                SELECT * FROM ejercicios
                WHERE id IN (SELECT id_ejercicio FROM fam_eje WHERE id_familia IN (SELECT id FROM familia WHERE nombre = ?))
            """,[familia])
            return cursor.fetchall()
    except sqlite3.Error as e:
        print(e)
    finally:
        con.close()

def registrar_serie(ejercicio, user, series):
    con=conectar()
    cursor=con.cursor()
    try:
        cursor.execute("SELECT id FROM ejercicios WHERE nombre=?",[ejercicio])
        ejer_id=cursor.fetchone()[0]
        for serie in series:
            cursor.execute("""
                INSERT INTO series(id_ejercicio, id_usuario, peso, repeticiones, fecha)
                VALUES (?, ?, ?, ?, strftime('%d-%m-%Y', 'now', 'localtime'))
            """, [ejer_id, user, serie[1], serie[0]])
        con.commit()
    except sqlite3.Error as e:
        print(e)
    finally:
        con.close()

def extraer_series(user, fecha):
    con=conectar()
    cursor=con.cursor()
    try:
        entrenamiento={}
        cursor.execute("SELECT id_ejercicio FROM series WHERE id_usuario=? AND fecha=? GROUP BY id_ejercicio ORDER BY id",[int(user),fecha])
        ejercicios=cursor.fetchall()
        for ejercicio in ejercicios:
            cursor.execute("SELECT nombre FROM ejercicios WHERE id=?",[ejercicio[0]])
            nombre=cursor.fetchone()[0]
            cursor.execute("SELECT * FROM series WHERE id_ejercicio=? AND id_usuario=? AND fecha=?",[ejercicio[0],user,fecha])
            series=cursor.fetchall()
            series_data=[]
            for serie in series:
                series_data.append([serie[3], serie[4]])

            entrenamiento[nombre]=series_data

        return entrenamiento
    except sqlite3.Error as e:
        print(e)
    finally:
        con.close()