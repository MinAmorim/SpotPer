from flask import Blueprint, jsonify
from db import cnxn, cursor

faixa_bp = Blueprint('faixa', __name__)


@faixa_bp.route('/faixa')
def getTracks():
    query = """
        SELECT 
            f.num_faixa, 
            f.id_album, 
            f.descricao, 
            f.tempo_duracao, 
            f.tipo_gravacao, 
            f.id_tipo_composicao,
            c.nome as nome_compositor,
            i.nome as nome_interprete,
            comp.descricao as nome_tipo_composicao
        FROM faixa f
        JOIN album a ON f.id_album = a.id_album
        -- Ajuste esses JOINS conforme o nome real das suas tabelas auxiliares
        LEFT JOIN faixa_compositor fc ON f.num_faixa = fc.num_faixa AND f.id_album = fc.id_album
        LEFT JOIN compositor c ON fc.id_compositor = c.id_compositor
        LEFT JOIN faixa_interprete fi ON f.num_faixa = fi.num_faixa AND f.id_album = fi.id_album
        LEFT JOIN interprete i ON fi.id_interprete = i.id_interprete
        LEFT JOIN tipo_composicao comp ON f.id_tipo_composicao = comp.id_tipo_composicao
        ORDER BY f.id_album, f.num_faixa
    """
    
    cursor.execute(query)
    rows = cursor.fetchall()
    
    faixas = []
    for row in rows:
        faixas.append({
            'num_faixa': row[0],
            'id_album': row[1],
            'nome_musica': row[2],     
            'duracao': float(row[3]),   
            'tipo_gravacao': row[4],
            'id_tipo_composicao': row[5],
            'nome_compositor': row[6],
            'nome_interprete': row[7],
            'tipo_composicao_desc': row[8]
        })
        
    return jsonify(faixas)

@faixa_bp.route('/faixa/album/<int:id_album>')
def getTracksByAlbum(id_album):
   
    query = """
        SELECT num_faixa, id_album, descricao, tempo_duracao, tipo_gravacao, id_tipo_composicao
        FROM faixa
        WHERE id_album = ?
        ORDER BY num_faixa
    """
    
    rows = cursor.execute(query, (id_album,)).fetchall()
    
    if not rows:
        return jsonify({'message': 'Nenhuma faixa encontrada para este álbum'}), 404

    data = []
    for row in rows:
        data.append({
            'num_faixa': row[0],
            'id_album': row[1],
            'nome_musica': row[2],
            'duracao': str(row[3]),
            'tipo_gravacao': row[4],
            'id_tipo_composicao': row[5]
        })
        
    return jsonify(data)


@faixa_bp.route('/faixa/<int:id_album>/<int:num_faixa>')
def getTrackSpecific(id_album, num_faixa):
    query = "SELECT * FROM faixa WHERE id_album = ? AND num_faixa = ?"
    row = cursor.execute(query, (id_album, num_faixa)).fetchone()
    
    if row:
        return jsonify({
            'num_faixa': row[0],
            'id_album': row[1],
            'descricao': row[2],
            'tempo_duracao': str(row[3]),
            'tipo_gravacao': row[4],
            'id_tipo_composicao': row[5]
        })
        
    return jsonify({'message': 'Faixa não encontrada'}), 404