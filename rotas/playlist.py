from flask import Blueprint, jsonify, request
from db import cnxn, cursor
import datetime

playlist_bp = Blueprint('playlist', __name__)


@playlist_bp.route('/catalogo-completo', methods=['GET'])
def getCatalogo():
    query = """
        SELECT a.id_album, a.descricao AS nome_album, 
               f.num_faixa, f.descricao AS nome_musica, f.tempo_duracao
        FROM album a
        JOIN faixa f ON a.id_album = f.id_album
        ORDER BY a.descricao, f.num_faixa
    """
    cursor.execute(query)
    
    catalogo = {}
    
    for row in cursor.fetchall():
        id_album = row[0]
        if id_album not in catalogo:
            catalogo[id_album] = {
                'id_album': id_album,
                'nome_album': row[1],
                'faixas': []
            }
        
        catalogo[id_album]['faixas'].append({
            'num_faixa': row[2],
            'nome_musica': row[3],
            'duracao': float(row[4])
        })
        
    return jsonify(list(catalogo.values()))



@playlist_bp.route('/playlist', methods=['POST']) 
def createPlaylist():
    data = request.get_json()
    
    if not data or 'nome' not in data:
        return jsonify({'erro': 'O campo nome é obrigatório'}), 400

    data_hoje = datetime.date.today()
    
    query_playlist = """
        INSERT INTO playlist (nome, data_criacao, tempo_total_execucao) 
        OUTPUT INSERTED.id_playlist
        VALUES (?, ?, 0)
    """
    
   
    id_playlist = cursor.execute(query_playlist, (data['nome'], data_hoje)).fetchone()[0]

    
    if 'faixas' in data and isinstance(data['faixas'], list):
        query_faixa = """
            INSERT INTO faixa_playlist (id_playlist, id_album, num_faixa) 
            VALUES (?, ?, ?)
        """
        for item in data['faixas']:
            cursor.execute(query_faixa, (id_playlist, item['id_album'], item['num_faixa']))
    
    cnxn.commit()
    
    return jsonify({
        'message': 'Playlist criada com sucesso',
        'id_playlist': id_playlist,
        'nome': data['nome'],
        'faixas_adicionadas': len(data.get('faixas', []))
    }), 201



@playlist_bp.route('/playlist', methods=['GET']) 
def getPlaylists():
    query = """
    SELECT 
        p.id_playlist, 
        p.nome, 
        p.data_criacao, 
        COUNT(fp.num_faixa) as qtd_musicas,
        SUM(f.tempo_duracao) as tempo_total_segundos
    FROM playlist p
    LEFT JOIN faixa_playlist fp ON p.id_playlist = fp.id_playlist
    LEFT JOIN faixa f ON fp.id_album = f.id_album AND fp.num_faixa = f.num_faixa
    GROUP BY p.id_playlist, p.nome, p.data_criacao
    ORDER BY p.id_playlist ASC
    """
    
    cursor.execute(query)
    
    playlists = []
    for row in cursor.fetchall():
        total_segundos = row[4] if row[4] else 0
        minutos = int(total_segundos // 60)
        segundos = int(total_segundos % 60)
        tempo_fmt = f"{minutos}:{segundos:02d}"

        playlists.append({
            'id_playlist': row[0], 
            'nome': row[1],
            'data_criacao': str(row[2]),
            'num_musicas': row[3],
            'tempo_total_formatado': tempo_fmt
        })
    return jsonify(playlists)


@playlist_bp.route('/playlist/<int:id>', methods=['GET']) 
def getPlaylist(id):
    query = "SELECT id_playlist, nome, data_criacao FROM playlist WHERE id_playlist = ?"
    row = cursor.execute(query, (id,)).fetchone()
    
    if row:
        return jsonify({
            'id_playlist': row[0],
            'nome': row[1],
            'data_criacao': str(row[2])
        })
    return jsonify({'message': 'Playlist não encontrada'}), 404



@playlist_bp.route('/playlist/<int:id>', methods=['DELETE']) 
def deletePlaylist(id):
    row = cursor.execute("SELECT id_playlist FROM playlist WHERE id_playlist = ?", (id,)).fetchone()
    if not row:
        return jsonify({'message': 'Playlist não encontrada'}), 404    
    cursor.execute("DELETE FROM playlist WHERE id_playlist = ?", (id,))
    cnxn.commit()
    
    return jsonify({'message': 'Playlist deletada com sucesso'})