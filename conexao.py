
import mysql.connector

def conectar():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root@root",
        database="achados_perdidos"
    )
