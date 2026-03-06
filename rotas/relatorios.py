from flask import Blueprint, jsonify
from db import cursor

relatorios_bp = Blueprint('relatorios', __name__)

# (a) albuns com preço acima da média
@relatorios_bp.route('/relatorios/albuns-caros')
def get_albuns_caros():
    query = """
        SELECT id_album, descricao, preco_compra
        FROM album
        WHERE preco_compra > (SELECT AVG(preco_compra) FROM album)
    """
    rows = cursor.execute(query).fetchall()
    return jsonify([{'id': r[0], 'titulo': r[1], 'preco': float(r[2])} for r in rows])

# (b) gravadora com mais playlists de Dvorack
@relatorios_bp.route('/relatorios/gravadora-dvorack')
def get_gravadora_dvorack():
    query = """
        SELECT TOP 1 
            g.nome AS Nome_Gravadora,
            COUNT(DISTINCT fp.id_playlist) AS Qtd_Playlists
        FROM gravadora g
        JOIN album a ON g.cod_gravadora = a.cod_gravadora
        JOIN faixa_compositor fc ON a.id_album = fc.id_album
        JOIN compositor c ON fc.id_compositor = c.id_compositor
        JOIN faixa_playlist fp ON fc.id_album = fp.id_album AND fc.num_faixa = fp.num_faixa
        WHERE c.nome LIKE '%Dvorack%'
        GROUP BY g.nome
        ORDER BY Qtd_Playlists DESC
    """
    row = cursor.execute(query).fetchone()
    if row:
        return jsonify({'gravadora': row[0], 'qtd_playlists': row[1]})
    return jsonify({'message': 'Nenhuma gravadora encontrada'}), 404

# (c) compositor com mais faixas em playlists
@relatorios_bp.route('/relatorios/compositor-top')
def get_compositor_top():
    query = """
        SELECT TOP 1 c.nome, COUNT(*) AS total_faixas
        FROM compositor c
        JOIN faixa_compositor cf ON c.id_compositor = cf.id_compositor
        JOIN faixa_playlist fp ON cf.num_faixa = fp.num_faixa AND cf.id_album = fp.id_album
        GROUP BY c.id_compositor, c.nome
        ORDER BY total_faixas DESC
    """
    row = cursor.execute(query).fetchone()
    if row:
        return jsonify({'compositor': row[0], 'total_faixas': row[1]})
    return jsonify({'message': 'Sem dados'}), 404

# (d) playlists 100% barroco e concerto
@relatorios_bp.route('/relatorios/playlist-barroco')
def get_playlist_barroco():
    query = """
        SELECT P.nome
        FROM playlist P
        WHERE EXISTS (SELECT 1 FROM faixa_playlist WHERE id_playlist = P.id_playlist)
        AND NOT EXISTS (
            SELECT 1
            FROM faixa_playlist FP
            JOIN faixa F ON FP.id_album = F.id_album AND FP.num_faixa = F.num_faixa
            JOIN tipo_composicao TC ON F.id_tipo_composicao = TC.id_tipo_composicao
            JOIN faixa_compositor FC_Link ON F.id_album = FC_Link.id_album AND F.num_faixa = FC_Link.num_faixa
            JOIN compositor C ON FC_Link.id_compositor = C.id_compositor
            JOIN periodo_musical PM ON C.id_periodo = PM.id_periodo
            WHERE FP.id_playlist = P.id_playlist
            AND (TC.descricao <> 'Concerto' OR PM.descricao <> 'Barroco')
        )
    """
    rows = cursor.execute(query).fetchall()
    return jsonify([{'nome': r[0]} for r in rows])

# requisito 6 busca usando a função sql
@relatorios_bp.route('/relatorios/busca-compositor/<nome>')
def busca_por_compositor(nome):
    query = "SELECT * FROM FN_Albuns_Por_Compositor(?)"
    rows = cursor.execute(query, (nome,)).fetchall()
    
    lista = []
    for row in rows:
        lista.append({
            'id_album': row[0],
            'descricao': row[1],
            'preco': float(row[5]) if row[5] else 0
        })
    return jsonify(lista)