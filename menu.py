import requests
import sys

BASE_URL = "http://127.0.0.1:5000"


def get_json(path: str):
    
    try:
        r = requests.get(f"{BASE_URL}{path}")
        if r.status_code == 200:
            return r.json()
        
        if r.status_code != 404: 
            print(f" [Status {r.status_code}] {r.text}")
        return None
    except Exception as e:
        print(f" Erro de conexão com o servidor: {e}")
        return None

def post_json(path: str, payload: dict):
    
    try:
        r = requests.post(f"{BASE_URL}{path}", json=payload)
        return r
    except Exception as e:
        print(f" Erro de conexão com o servidor: {e}")
        return None

def delete_req(path: str):
    
    try:
        r = requests.delete(f"{BASE_URL}{path}")
        return r
    except Exception as e:
        print(f" Erro de conexão com o servidor: {e}")
        return None

def read_int(prompt: str) -> int:
    
    while True:
        s = input(prompt).strip()
        if s.isdigit():
            return int(s)
        print(" Por favor, digite apenas números.")

def pause():
    
    input("\n[Pressione Enter para continuar...]")


def exibir_lista_albuns(selecionar=False):
    
    albuns = get_json("/album")
    if not albuns:
        print("Nenhum álbum encontrado no catálogo.")
        return False

    titulo = "ESCOLHA UM ÁLBUM DO CATÁLOGO" if selecionar else "CATÁLOGO DE ÁLBUNS"
    print(f"\n=== {titulo} ===")
    print(f"{'ID':<5} | {'PREÇO':<10} | {'NOME DO ÁLBUM'}")
    print("-" * 55)
    for a in albuns:
        nome = a.get('descricao') or a.get('nome') or a.get('titulo') or "Sem Nome"
        preco = a.get('preco_compra') or 0
        aid = a.get('id_album')
        print(f"{aid:<5} | R$ {preco:<7} | {nome}")
    print("-" * 55)
    return True

def exibir_lista_playlists(selecionar=False):
    
    playlists = get_json("/playlist")
    if not playlists:
        print("Nenhuma playlist encontrada.")
        return False

    titulo = "ESCOLHA UMA PLAYLIST" if selecionar else "SUAS PLAYLISTS"
    print(f"\n=== {titulo} ===")
    print(f"{'ID':<5} | {'DATA CRIAÇÃO':<12} | {'NOME'}")
    print("-" * 50)
    for p in playlists:
        pid = p.get('id_playlist')
        data = p.get('data_criacao')
        nome = p.get('nome')
        print(f"{pid:<5} | {data:<12} | {nome}")
    print("-" * 50)
    return True

def exibir_faixas_do_album(id_album):
    
    faixas = get_json(f"/faixa/album/{id_album}")
    if not faixas:
        print(f" Álbum {id_album} não tem faixas cadastradas ou não existe.")
        return False

    print(f"\n>> Faixas disponíveis no Álbum {id_album}:")
    print(f"{'Nº':<5} | {'TIPO':<15} | {'NOME DA MÚSICA'}")
    print("-" * 60)
    for f in faixas:
        num = f.get('num_faixa')
        nome = f.get('nome_musica') or f.get('descricao') or f.get('nome') or "Sem Nome"
        tipo = f.get('tipo_composicao') or "Geral"
        
        if str(tipo) == '1': tipo = "Concerto"
        elif str(tipo) == '2': tipo = "Sinfonia"
        
        print(f"{num:<5} | {str(tipo):<15} | {nome}")
    print("-" * 60)
    return True



def func_listar_albuns():
    exibir_lista_albuns()
    pause()

def func_listar_faixas_album(): 
    if exibir_lista_albuns(selecionar=True):
        aid = read_int("Digite o ID do álbum para ver as faixas: ")
        exibir_faixas_do_album(aid)
    pause()

def func_criar_playlist(): 
    print("\n=== CRIAR NOVA PLAYLIST ===")
    nome = input("Nome da nova Playlist: ").strip()
    if not nome:
        print("Nome inválido.")
        return

    print("\nPara criar a playlist, escolha a primeira música:")
    
    if not exibir_lista_albuns(selecionar=True):
        return
    id_album = read_int("Digite o ID do Álbum: ")
    
    if exibir_faixas_do_album(id_album):
        num_faixa = read_int("Digite o NÚMERO da faixa para adicionar: ")
        
        dados = {
            "nome": nome,
            "faixas": [{"id_album": id_album, "num_faixa": num_faixa}]
        }
        
        resp = post_json("/playlist", dados)
        if resp and (resp.status_code == 200 or resp.status_code == 201):
            print(f"\n  Playlist '{nome}' criada.")
            print(f"ID da nova playlist: {resp.json().get('id_playlist')}")
        else:
            print(f"\n Erro ao criar: {resp.text if resp else 'Sem resposta'}")
    pause()

def func_listar_playlists(): 
    exibir_lista_playlists()
    pause()

def func_ver_musicas_playlist(): 
    if exibir_lista_playlists(selecionar=True):
        pid = read_int("Digite o ID da playlist para ver o conteúdo: ")
        
        musicas = get_json(f"/faixaplaylist/{pid}")
        if musicas:
            print(f"\n=== MÚSICAS NA PLAYLIST {pid} ===")
            print(f"{'ALBUM':<8} | {'FAIXA':<8} | {'MÚSICA'}")
            print("-" * 50)
            for m in musicas:
                aid = m.get('id_album')
                num = m.get('num_faixa')
                nome = m.get('descricao') or m.get('nome') or m.get('nome_musica')
                print(f"{aid:<8} | {num:<8} | {nome}")
            print("-" * 50)
        else:
            print("\n(Esta playlist está vazia)")
    pause()

def func_adicionar_musica(): 
    print("\n=== ADICIONAR MÚSICA EXISTENTE À PLAYLIST ===")
    print("(Aqui você escolhe uma música que JÁ ESTÁ no catálogo e vincula à sua lista)")
    
    print("\n--- PASSO 1: EM QUAL PLAYLIST VAMOS MEXER? ---")
    if not exibir_lista_playlists(selecionar=True):
        return
    pid = read_int("Digite o ID da Playlist destino: ")

    print("\n--- PASSO 2: PROCURAR MÚSICA NO CATÁLOGO ---")
    if not exibir_lista_albuns(selecionar=True):
        return
    aid = read_int("Digite o ID do Álbum onde a música está: ")

    if exibir_faixas_do_album(aid):
        print("\n(Lembre-se: Só é possível escolher faixas listadas acima)")
        num = read_int("Digite o NÚMERO da Faixa que você quer copiar para a playlist: ")

        dados = {"id_playlist": pid, "id_album": aid, "num_faixa": num}
        resp = post_json("/faixaplaylist", dados)
        
        if resp and resp.status_code == 200:
            print(f"\n A música foi vinculada à playlist {pid}.")
        elif resp and resp.status_code == 201:
             print(f"\n  A música foi vinculada à playlist {pid}.")
        else:
            try:
                msg = resp.json().get('message')
                if msg and "PRIMARY KEY" in msg:
                    print("\n Essa música JÁ ESTÁ na playlist. Não precisa adicionar de novo.")
                elif msg and "FOREIGN KEY" in msg:
                     print("\n Erro: Essa faixa não existe no álbum selecionado.")
                else:
                    print(f"\nErro: {msg or resp.text}")
            except:
                print(f"\nErro técnico: {resp.text}")
    pause()

def func_remover_musica(): 
    print("\n--- PASSO 1: ESCOLHA A PLAYLIST ---")
    if not exibir_lista_playlists(selecionar=True):
        return
    pid = read_int("ID da Playlist para editar: ")

    print(f"\n--- PASSO 2: VEJA AS MÚSICAS (Playlist {pid}) ---")
    musicas = get_json(f"/faixaplaylist/{pid}")
    
    if not musicas:
        print("Playlist vazia ou inexistente.")
        pause()
        return

    print(f"{'ID ALBUM':<10} | {'NUM FAIXA':<10} | {'NOME DA MÚSICA'}")
    print("-" * 60)
    for m in musicas:
        aid = m.get('id_album')
        num = m.get('num_faixa')
        nome = m.get('descricao') or m.get('nome') or "Sem nome"
        print(f"{aid:<10} | {num:<10} | {nome}")
    print("-" * 60)

    print("\n--- PASSO 3: REMOVER ---")
    aid_input = read_int("Digite o ID DO ÁLBUM da música: ")
    num_input = read_int("Digite o NÚMERO DA FAIXA da música: ")

    if input("Tem certeza? (S/N): ").lower() == 's':
        resp = delete_req(f"/faixaplaylist/{pid}/{aid_input}/{num_input}")
        if resp:
            try:
                msg = resp.json().get('message', 'Removido')
            except:
                msg = resp.text
            print(f"\nResultado: {msg}")
    else:
        print("Cancelado.")
    pause()

def func_catalogo_completo(): 
    catalogo = get_json("/catalogo-completo")
    if not catalogo:
        return

    print("\n=== CATÁLOGO COMPLETO ===")
    for album in catalogo:
        aid = album.get('id_album') or album.get('id')
        nome_a = album.get('nome_album') or album.get('descricao')
        print(f"\n ID [{aid}] - {nome_a}")
        
        faixas = album.get('faixas', [])
        if faixas:
            for f in faixas:
                num = f.get('num_faixa')
                nome_f = f.get('nome_musica') or f.get('descricao') or f.get('nome')
                print(f"   └─ {num}: {nome_f}")
        else:
            print("   └─ (Vazio)")
    pause()

def func_relatorios(): 
    while True:
        print("\n" + "="*40)
        print("   RELATÓRIOS E CONSULTAS AVANÇADAS")
        print("="*40)
        print("a. Álbuns com preço > média")
        print("b. Gravadora com maior numero de playlists (Dvorack)")
        print("c. Compositor com maior numero de faixas (Playlists)")
        print("d. Playlists 100% Barroco/Concerto")
        print("e. Buscar Álbuns por Compositor (Func)")
        print("0. Voltar")
        
        op = input("\nEscolha: ").lower().strip()
        
        if op == 'a':
            dados = get_json("/relatorios/albuns-caros")
            if dados:
                print(f"\n{'ID':<5} | {'PREÇO':<10} | {'ÁLBUM'}")
                print("-" * 50)
                for d in dados:
                    print(f"{d['id']:<5} | R$ {d['preco']:<7} | {d['titulo']}")
            else:
                print("\nNenhum álbum acima da média ou erro ao buscar.")
                    
        elif op == 'b':
            dados = get_json("/relatorios/gravadora-dvorack")
            if dados and 'gravadora' in dados:
                print(f"\n Gravadora com mais playlists (Dvorack): {dados['gravadora']}")
                print(f"   Total de Playlists: {dados['qtd_playlists']}")
            else:
                print("\nNenhuma gravadora encontrada com esse critério.")

        elif op == 'c':
            dados = get_json("/relatorios/compositor-top")
            if dados and 'compositor' in dados:
                print(f"\n🎵 Compositor Mais Popular: {dados['compositor']}")
                print(f"   Total de faixas em playlists: {dados['total_faixas']}")
            else:
                print("\nNenhum dado encontrado.")

        elif op == 'd':
            dados = get_json("/relatorios/playlist-barroco")
            if dados:
                print("\n=== Playlists 100% Concerto & Barroco ===")
                for p in dados:
                    print(f" {p['nome']}")
            else:
                print("\nNenhuma playlist atende a esse critério rigoroso.")
                
        elif op == 'e':
            
            nome = input("digite o nome (ou parte) do compositor: ").strip()
            if nome:
                dados = get_json(f"/relatorios/busca-compositor/{nome}")
                if dados:
                    print(f"\n albuns contendo obras de '{nome}':")
                    for a in dados:
                        print(f"- [ID {a['id_album']}] {a['descricao']} (R$ {a['preco']})")
                else:
                    print(f"neenhum álbum encontrado para '{nome}'.")
                
        elif op == '0':
            break
        
        pause()


def menu():
    while True:
        print("\n" + "="*40)
        print("   SPOTPER - SISTEMA DE GESTÃO DE MÚSICA")
        print("="*40)
        print("1. Listar Álbuns (Catálogo)")
        print("2. Listar Faixas de um Álbum")
        print("3. Criar Nova Playlist")
        print("4. Listar Playlists")
        print("5. Ver Músicas de uma Playlist")
        print("6. Pegar música do Catálogo e pôr na Playlist")
        print("7. Remover música de Playlist")
        print("8. Catálogo Completo")
        print("9. Relatórios e Consultas")
        print("0. Sair")
        
        op = input("\nEscolha uma opção: ").strip()

        if op == '1': func_listar_albuns()
        elif op == '2': func_listar_faixas_album()
        elif op == '3': func_criar_playlist()
        elif op == '4': func_listar_playlists()
        elif op == '5': func_ver_musicas_playlist()
        elif op == '6': func_adicionar_musica()
        elif op == '7': func_remover_musica()
        elif op == '8': func_catalogo_completo()
        elif op == '9': func_relatorios()
        elif op == '0': 
            print("Saindo do sistema...")
            sys.exit()
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    try:
        print(f"Conectando ao servidor em {BASE_URL}...")
        requests.get(BASE_URL)
        print("conectado com sucesso!")
        menu()
    except:
        print("\n ERRO CRÍTICO: O servidor Python (app.py) não está rodando")
        print("Por favor, abra outro terminal e execute: python3 app.py")