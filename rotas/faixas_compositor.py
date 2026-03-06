from flask import Blueprint, jsonify, request
from db import cnxn, cursor

faixa_compositor_bp = Blueprint('faixa_compositor', __name__)

@faixa_compositor_bp.route('/faixacompositor') 
def getFaixaCompositores():
    cursor.execute("SELECT * from FaixasCompositorAux")
    faixacompositores = []
    for row in cursor.fetchall():
        faixacompositores.append({
            'id_compositor': row[0],
            'id_faixa': row[1]
        })
    return jsonify(faixacompositores)

@faixa_compositor_bp.route('/faixacompositor/<int:id>') 
def getFaixaCompositor(id):
    query = "SELECT * FROM FaixasCompositorAux WHERE id_faixa=?"
    rows = cursor.execute(query, (id,)).fetchall()     
    if rows:
        resultado = []
        for row in rows:
            resultado.append({
                'id_compositor': row[0],
                'id_faixa': row[1]
            })
        return jsonify(resultado)
        
    return jsonify({'message': 'Faixa - compositor não encontrado'}), 404