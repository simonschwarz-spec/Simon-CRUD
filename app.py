
from flask import Flask, request, jsonify
from flask_cors import CORS
from conexao import conectar

app = Flask(__name__)
CORS(app)

# [R] READ - Listar todos os itens cadastrados
@app.route("/itens", methods=["GET"])
def listar_itens():
    conn = conectar()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM itens ORDER BY id DESC")
    itens = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(itens), 200


# [C] CREATE - Cadastrar um novo item perdido
@app.route("/itens", methods=["POST"])
def criar_item():
    dados = request.get_json()

    if not dados or not dados.get("titulo") or not dados.get("local_encontrado") or not dados.get("data_encontro"):
        return jsonify({"erro": "Título, local e data são obrigatórios"}), 400

    conn = conectar()
    cursor = conn.cursor()

    sql = """
    INSERT INTO itens (titulo, descricao, local_encontrado, data_encontro)
    VALUES (%s, %s, %s, %s)
    """

    valores = (
        dados["titulo"],
        dados.get("descricao", ""),
        dados["local_encontrado"],
        dados["data_encontro"]
    )

    cursor.execute(sql, valores)
    conn.commit()

    novo_id = cursor.lastrowid

    cursor.close()
    conn.close()

    return jsonify({"mensagem": "Item cadastrado!", "id": novo_id}), 201


# [U] UPDATE - Atualizar um item existente
@app.route("/itens/<int:id>", methods=["PUT"])
def devolve_item(id):
    dados = request.get_json()

    if not dados:
        return jsonify({"erro": "Dados não enviados"}), 400

    retirado_por = dados.get("retirado_por")

    if not retirado_por or not retirado_por.strip():
        return jsonify({"erro": "Insira o nome de quem retirou o item"}), 400

    conn = conectar()
    cursor = conn.cursor()

    sql = """
    UPDATE itens
    SET retirado_por = %s, status = 'Devolvido'
    WHERE id = %s AND status = 'Disponível'
    """

    cursor.execute(sql, (retirado_por.strip(), id))
    conn.commit()

    linhas_afetadas = cursor.rowcount

    cursor.close()
    conn.close()

    if linhas_afetadas == 0:
        return jsonify({"erro": "Item não encontrado ou já devolvido"}), 404

    return jsonify({"mensagem": "Devolução registrada com sucesso!"}), 200


# [D] DELETE - Excluir um registro pelo ID
@app.route("/itens/<int:id>", methods=["DELETE"])
def deletar_item(id):
    conn = conectar()
    cursor = conn.cursor()

    sql = "DELETE FROM itens WHERE id = %s"
    cursor.execute(sql, (id,))
    conn.commit()

    linhas_afetadas = cursor.rowcount

    cursor.close()
    conn.close()

    if linhas_afetadas == 0:
        return jsonify({"erro": "Item não encontrado"}), 404

    return jsonify({"mensagem": "Item removido do sistema!"}), 200


if __name__ == "__main__":
    app.run(debug=True, port=5000)
