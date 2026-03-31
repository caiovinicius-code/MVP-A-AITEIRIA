from banco import conectar

conn = conectar()
cursor = conn.cursor()

nome = "João"
telefone = "99999-9999"

cursor.execute(
    "INSERT INTO cliente (nome, telefone) VALUES (?, ?)",
    (nome, telefone)
)

conn.commit()
conn.close()

print("Cliente inserido com sucesso!")