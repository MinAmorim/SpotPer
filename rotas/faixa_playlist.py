from flask import Blueprint, jsonify, request
from db import cnxn, cursor

faixa_playlist_bp = Blueprint('faixa_playlist', __name__)


@faixa_playlist_bp.route('/faixaplaylist') 
def getFaixasPlaylists():
    query = "SELECT id_playlist, id_album, num_faixa, quantidade_tocada, data_ultima_vez_tocada FROM faixa_playlist"
    rows = cursor.execute(query).fetchall()
    
    if not rows:
        return jsonify({'message': 'Nenhuma faixa encontrada em playlists'}), 404

    faixas = []
    for row in rows:
        faixas.append({
            'id_playlist': row[0],
            'id_album': row[1],
            'num_faixa': row[2],
            'quantidade_tocada': row[3],
            'data_ultima_vez_tocada': str(row[4]) if row[4] else None
        })

    return jsonify(faixas)


@faixa_playlist_bp.route('/faixaplaylist/<int:id_playlist>') 
def getFaixasByPlaylist(id_playlist):
    
    query = """
    SELECT 
        FP.id_playlist, 
        FP.id_album, 
        FP.num_faixa, 
        FP.quantidade_tocada, 
        FP.data_ultima_vez_tocada,
        F.descricao as nome_musica,   
        F.tempo_duracao as duracao
    FROM faixa_playlist FP
    JOIN faixa F ON FP.id_album = F.id_album AND FP.num_faixa = F.num_faixa
    WHERE FP.id_playlist = ?
    """
    
    rows = cursor.execute(query, (id_playlist,)).fetchall()
    
    if not rows:
        return jsonify({'message': 'Playlist vazia ou não encontrada'}), 404
        
    faixas = []
    for row in rows:
        faixas.append({
            'id_playlist': row[0],
            'id_album': row[1],
            'num_faixa': row[2],
            'quantidade_tocada': row[3],
            'data_ultima_vez_tocada': str(row[4]) if row[4] else None,
            'nome_musica': row[5],
            'duracao': str(row[6])
        })

    return jsonify(faixas)

@faixa_playlist_bp.route('/faixaplaylist/<int:id_playlist>/<int:id_album>/<int:num_faixa>') 
def getFaixaByPlaylistSpecific(id_playlist, id_album, num_faixa):
    query = """
        SELECT id_playlist, id_album, num_faixa, quantidade_tocada, data_ultima_vez_tocada 
        FROM faixa_playlist 
        WHERE id_playlist=? AND id_album=? AND num_faixa=?
    """
    row = cursor.execute(query, (id_playlist, id_album, num_faixa)).fetchone()

    if row:
        return jsonify({
            'id_playlist': row[0],
            'id_album': row[1],
            'num_faixa': row[2],
            'quantidade_tocada': row[3],
            'data_ultima_vez_tocada': str(row[4]) if row[4] else None
        })

    return jsonify({'message': 'Faixa não encontrada nesta playlist'}), 404

@faixa_playlist_bp.route('/faixaplaylist/', methods=['POST'])
def postFaixaPlaylist():
    data = request.json 
    
    
    if not data or 'id_playlist' not in data or 'id_album' not in data or 'num_faixa' not in data:
        return jsonify({"message": "Faltando id_playlist, id_album ou num_faixa"}), 400
        
    try:
        query = """
            INSERT INTO faixa_playlist (id_playlist, id_album, num_faixa) 
            VALUES (?, ?, ?)
        """
        cursor.execute(query, (data['id_playlist'], data['id_album'], data['num_faixa']))
        cnxn.commit()
        return jsonify({"message": "Faixa adicionada com sucesso!"}), 201
    except Exception as e:
        return jsonify({"message": f"Erro ao inserir: {str(e)}"}), 500


@faixa_playlist_bp.route('/faixaplaylist/<int:id_playlist>/<int:id_album>/<int:num_faixa>', methods=['DELETE'])
def deleteFaixaPlaylist(id_playlist, id_album, num_faixa):
    query = "DELETE FROM faixa_playlist WHERE id_playlist=? AND id_album=? AND num_faixa=?"
    cursor.execute(query, (id_playlist, id_album, num_faixa))
    cnxn.commit()

    return jsonify({'message': 'Faixa removida da Playlist'})