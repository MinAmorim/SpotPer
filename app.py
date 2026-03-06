import config
from flask import Flask
from db import cnxn 

app = Flask(__name__)


from rotas.album import album_bp
from rotas.playlist import playlist_bp
from rotas.faixas import faixa_bp
from rotas.compositor import compositor_bp
from rotas.interprete import interprete_bp
from rotas.gravadora import gravadora_bp
from rotas.composicao import composicao_bp 
from rotas.periodo_musical import periodo_musical_bp

from rotas.faixa_playlist import faixa_playlist_bp
from rotas.faixas_compositor import faixa_compositor_bp
from rotas.faixas_interprete import faixa_interprete_bp

from rotas.relatorios import relatorios_bp

app.register_blueprint(album_bp)
app.register_blueprint(playlist_bp)
app.register_blueprint(faixa_bp)
app.register_blueprint(compositor_bp)
app.register_blueprint(interprete_bp)
app.register_blueprint(gravadora_bp)
app.register_blueprint(composicao_bp)
app.register_blueprint(periodo_musical_bp)

app.register_blueprint(faixa_playlist_bp)
app.register_blueprint(faixa_compositor_bp)
app.register_blueprint(faixa_interprete_bp)

app.register_blueprint(relatorios_bp)    

@app.route('/')
def home():
    return "<h1>SpotPer API está rodando</h1><p>Todas as rotas foram carregadas.</p>"

if __name__ == '__main__':
    app.run(port=5000, debug=True)