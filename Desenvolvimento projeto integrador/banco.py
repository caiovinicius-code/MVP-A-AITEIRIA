import sqlite3

def conectar():
    conn = sqlite3.connect('banco.db')
    return conn