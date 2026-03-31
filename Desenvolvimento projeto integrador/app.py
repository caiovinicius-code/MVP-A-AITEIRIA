from flask import Flask, render_template, request, redirect
from banco import conectar

app = Flask(__name__)

# LISTAR CLIENTES
@app.route('/clientes')
def listar_clientes():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM cliente")
    clientes = cursor.fetchall()
    conn.close()
    return render_template('clientes.html', clientes=clientes)

# CADASTRAR CLIENTE
@app.route('/clientes/novo', methods=['GET', 'POST'])
def novo_cliente():
    if request.method == 'POST':
        nome = request.form['nome']
        telefone = request.form['telefone']

        conn = conectar()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO cliente (nome, telefone) VALUES (?, ?)",
            (nome, telefone)
        )
        conn.commit()
        conn.close()

        return redirect('/clientes')

    return render_template('novo_cliente.html')

# EXCLUIR CLIENTE
@app.route('/clientes/excluir/<int:id>')
def excluir_cliente(id):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM cliente WHERE id_cliente = ?", (id,))
    conn.commit()
    conn.close()

    return redirect('/clientes')

if __name__ == '__main__':
    app.run(debug=True)