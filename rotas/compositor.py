from flask import Blueprint, jsonify, request 
from db import cnxn, cursor

compositor_bp = Blueprint('compositor', __name__)

@compositor_bp.route('/compositor')
def getCompositores():
    query = """
        SELECT id_compositor, nome, data_nascimento, data_morte, pais_nasc, cidade_nasc, id_periodo 
        FROM compositor
    """
    cursor.execute(query)
    
    compositores = []
    for row in cursor.fetchall():
        compositores.append({
            'id': row[0],
            'nome': row[1],
            'data_nascimento': str(row[2]) if row[2] else None,
            'data_morte': str(row[3]) if row[3] else None,
            'pais': row[4],
            'cidade': row[5],
            'id_periodo_musical': row[6]
        })
    return jsonify(compositores)

@compositor_bp.route('/compositor/<int:id>')
def getCompositor(id):
    query = """
        SELECT id_compositor, nome, data_nascimento, data_morte, pais_nasc, cidade_nasc, id_periodo 
        FROM compositor 
        WHERE id_compositor = ?
    """
    row = cursor.execute(query, (id,)).fetchone()
    
    if row:
        return jsonify({
            'id': row[0],
            'nome': row[1],
            'data_nascimento': str(row[2]) if row[2] else None,
            'data_morte': str(row[3]) if row[3] else None,
            'pais': row[4],
            'cidade': row[5],
            'id_periodo_musical': row[6]
        })
    return jsonify({'message': 'Compositor não encontrado'}), 404