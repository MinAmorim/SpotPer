from flask import Blueprint, jsonify
from db import cursor

periodo_musical_bp = Blueprint('periodo_musical', __name__)


@periodo_musical_bp.route('/periodo')
def getPeriodos():
    query = "SELECT id_periodo, descricao, inicio_periodo, fim_periodo FROM periodo_musical"
    cursor.execute(query)
    
    periodos = []
    for row in cursor.fetchall():
        periodos.append({
            'id_periodo': row[0],
            'descricao': row[1],
            'inicio_periodo': str(row[2]),
            'fim_periodo': str(row[3]) if row[3] else None
        })
    return jsonify(periodos)


@periodo_musical_bp.route('/periodo/<int:id>')
def getPeriodo(id):
    query = "SELECT id_periodo, descricao, inicio_periodo, fim_periodo FROM periodo_musical WHERE id_periodo = ?"
    
    row = cursor.execute(query, (id,)).fetchone()
    
    if row:
        return jsonify({
            'id_periodo': row[0],
            'descricao': row[1],
            'inicio_periodo': str(row[2]),
            'fim_periodo': str(row[3]) if row[3] else None
        })
        
    return jsonify({'message': 'Período musical não encontrado'}), 404