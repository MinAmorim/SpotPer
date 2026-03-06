from flask import Blueprint, jsonify
from db import cursor

interprete_bp = Blueprint('interprete', __name__)


@interprete_bp.route('/interprete', methods=['GET'])
def getInterpretes():
    cursor.execute("SELECT id_interprete, nome, tipo FROM interprete")
    
    lista_interpretes = []
    for row in cursor.fetchall():
        lista_interpretes.append({
            'id_interprete': row[0],
            'nome': row[1],
            'tipo': row[2]  
        })
    return jsonify(lista_interpretes)


@interprete_bp.route('/interprete/<int:id>', methods=['GET'])
def getInterpreteById(id):
    query = "SELECT id_interprete, nome, tipo FROM interprete WHERE id_interprete = ?"
    
    row = cursor.execute(query, (id,)).fetchone()
    
    if row:
        return jsonify({
            'id_interprete': row[0],
            'nome': row[1],
            'tipo': row[2]
        })
        
    return jsonify({'message': 'Intérprete não encontrado'}), 404