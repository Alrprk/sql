import sqlite3
import re #regular expressions


_IDENTIFIER_RE = re.compile(r'^[A-Za-z_][A-Za-z0-9_]*$') 

# luo db-tiedoston, jos sitä ei ole

conn = sqlite3.connect("test.db")


# luodaan kursori
cursor = conn.cursor()

# annetaan kursorille sql-lause

def create_table():

    cursor.execute("""CREATE TABLE IF NOT EXISTS tyontekija (
        id	INTEGER Primary key autoincrement,
        name TEXT NOT NULL) 
                """)
    #COMMIT-tulee käyttää INSERT, UPDATE, DELETE
    #oletuksena sqlite:ssa auto-commit mode päällä
    conn.commit() #tallentaa muutoksen pysyvästi

create_table()

def insert_to_table():
#region huono_tapa
    #huono tapa mahdollistaa sql-injektion (jos käyttäjän nimeä vaikka kysytään,
    #  hän voi syöttää nimen sijaan vahingollista sql syntaksia)
    #cursor.execute(" INSERT INTO tyontekija (name) VALUES ('"+ username + "')               )
    #parempi tapa: (estää injektion)
#endregion
    cursor.execute("INSERT INTO tyontekija (name) VALUES (?)",("RoopeAnkka",))
    conn.commit()

def insert_to(conn, table, columns:list, values:list):
    if not _IDENTIFIER_RE.match(table):
        raise ValueError(f"Invalid table name")
    cols_sql = ",".join(columns)
    placeholders = ",".join(["?"]*len(values))
    sql = f"""INSERT INTO {table} ({cols_sql}) VALUES ({placeholders})"""
    cursor = conn.cursor() # tässä ei tarvittaisi, mutta jos olisi vaikka luokan metodi

    try:
        cursor.execute(sql,values)
        conn.commit()
    #except jos halutaan logata tiedostoon tai konsoliin jotain
    finally: #tänne mennään joka tapauksessa onnistui try tai ei
        cursor.close()
        # conn.close()
 # with voi käyttää myös addi kanssa

insert_to(conn, "tyontekija",["name"],["Hulk"])
#jos olisi useamman ketän tieotja
#insert_to(con,"tyontekija",["address"],["Superman","Kotikuja 2", "super@hotmail.com"])
conn.close

#Harjoitus
#luo repo haluamallasi tavalla
#(kommentorivi/GIThubdesktop tms. git gui client tai suoraan Githubista)
#ja vie main.py tiedosto ja test.db omaan githubiisi.