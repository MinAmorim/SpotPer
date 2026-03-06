from flask import Blueprint, jsonify
from db import cursor 

album_bp = Blueprint('album', __name__)

@album_bp.route('/album', methods=['GET'])
def getAlbums():
    query = """
        SELECT id_album, descricao, tipo_compra, data_gravacao, 
               data_compra, preco_compra, cod_gravadora, meio_fisico 
        FROM album
    """
    
    try:
        cursor.execute(query)
        lista = []
        for row in cursor.fetchall():
            lista.append({
                'id_album': row[0],
                'descricao': row[1],
                'tipo_compra': row[2],
                'data_gravacao': str(row[3]),
                'data_compra': str(row[4]) if row[4] else None,
                'preco_compra': float(row[5]) if row[5] else 0.0,
                'cod_gravadora': row[6],
                'meio_fisico': row[7]
            })
        return jsonify(lista)
    except Exception as e:
        return jsonify({'erro': str(e)}), 500


@album_bp.route('/album/<int:id>', methods=['GET'])
def getAlbumDetalhe(id):
    query = """
        SELECT id_album, descricao, tipo_compra, data_gravacao, 
               data_compra, preco_compra, cod_gravadora, meio_fisico 
        FROM album 
        WHERE id_album = ?
    """
    
    
    row = cursor.execute(query, (id,)).fetchone()
    
    if row:
        return jsonify({
            'id_album': row[0],
            'descricao': row[1],
            'tipo_compra': row[2],
            'data_gravacao': str(row[3]),
            'data_compra': str(row[4]) if row[4] else None,
            'preco_compra': float(row[5]) if row[5] else 0.0,
            'cod_gravadora': row[6],
            'meio_fisico': row[7]
        })
        
    return jsonify({'message': 'Álbum não encontrado'}), 404