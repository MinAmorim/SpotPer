from flask import Blueprint, jsonify
from db import cursor

gravadora_bp = Blueprint('gravadora', __name__)

@gravadora_bp.route('/gravadora', methods=['GET'])
def getGravadoras():
    query = "SELECT cod_gravadora, nome, home_page, rua, cidade, pais FROM gravadora"
    cursor.execute(query)
    
    gravadoras = []
    for row in cursor.fetchall():
        gravadoras.append({
            'cod_gravadora': row[0], 
            'nome': row[1],
            'home_page': row[2],
            'endereco_formatado': f"{row[3]} - {row[4]}, {row[5]}" 
        })
    return jsonify(gravadoras)


@gravadora_bp.route('/gravadora/<int:id>', methods=['GET'])
def getGravadora(id):
    query = "SELECT cod_gravadora, nome, home_page, rua, cidade, pais FROM gravadora WHERE cod_gravadora = ?"
    
    row = cursor.execute(query, (id,)).fetchone()

    if row:
        return jsonify({
            'cod_gravadora': row[0],
            'nome': row[1],
            'home_page': row[2],
            'endereco_formatado': f"{row[3]} - {row[4]}, {row[5]}", 
            'rua': row[3],
            'cidade': row[4],
            'pais': row[5]
        })

    return jsonify({'message': 'Gravadora não encontrada'}), 404