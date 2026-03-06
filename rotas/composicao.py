from flask import Blueprint, jsonify
from db import cursor 

composicao_bp = Blueprint('composicao', __name__)

@composicao_bp.route('/composicao', methods=['GET']) 
def getComposicoes(): 
    cursor.execute("SELECT id_tipo_composicao, descricao FROM tipo_composicao")
    
    composicoes = []
    for row in cursor.fetchall():
        composicoes.append({
            'id_tipo_composicao': row[0],
            'descricao': row[1]
        })
    return jsonify(composicoes)


@composicao_bp.route('/composicao/<int:id>', methods=['GET']) 
def getComposicao(id): 
    query = "SELECT id_tipo_composicao, descricao FROM tipo_composicao WHERE id_tipo_composicao = ?"
    row = cursor.execute(query, (id,)).fetchone()
    
    if row:
        return jsonify({
            'id_tipo_composicao': row[0],       
            'descricao': row[1]
        })
    
    return jsonify({'message': 'Tipo de composição não encontrada'}), 404