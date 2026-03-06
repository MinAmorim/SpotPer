from flask import Blueprint, jsonify
from db import cnxn, cursor

faixa_interprete_bp = Blueprint('faixa_interprete', __name__)


@faixa_interprete_bp.route('/faixainterprete')
def getFaixasInterpretes():
    cursor.execute("SELECT id_interprete, num_faixa, id_album FROM faixa_interprete")
    
    lista = []
    for row in cursor.fetchall():
        lista.append({
            'id_interprete': row[0],
            'num_faixa': row[1],
            'id_album': row[2]
        })
    return jsonify(lista)

@faixa_interprete_bp.route('/faixainterprete/album/<int:id_album>/faixa/<int:num_faixa>')
def getInterpretesDaFaixa(id_album, num_faixa):
    query = """
        SELECT id_interprete, num_faixa, id_album 
        FROM faixa_interprete 
        WHERE id_album = ? AND num_faixa = ?
    """
    rows = cursor.execute(query, (id_album, num_faixa)).fetchall()
    
    if rows:
        resultado = []
        for row in rows:
            resultado.append({
                'id_interprete': row[0], 
                'num_faixa': row[1],
                'id_album': row[2]
            })
        return jsonify(resultado)
    
    return jsonify({'message': 'Nenhum intérprete encontrado para esta faixa'}), 404


@faixa_interprete_bp.route('/faixainterprete/<int:id_album>/<int:num_faixa>/<int:id_interprete>')
def getVinculoUnico(id_album, num_faixa, id_interprete):
    query = """
        SELECT id_interprete, num_faixa, id_album 
        FROM faixa_interprete 
        WHERE id_album = ? AND num_faixa = ? AND id_interprete = ?
    """
    row = cursor.execute(query, (id_album, num_faixa, id_interprete)).fetchone()
    
    if row:
        return jsonify({
            'id_interprete': row[0],
            'num_faixa': row[1],
            'id_album': row[2]
        })
        
    return jsonify({'message': 'Vínculo não encontrado'}), 404