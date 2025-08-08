from pymongo import MongoClient
from bson import ObjectId

# =========================
# CONEXÃO COM O BANCO
# =========================
def conectar():
    URI = "mongodb+srv://shayder:maria9080@cluster0.hw8ejjq.mongodb.net/gamehub?retryWrites=false&w=majority"
    client = MongoClient(URI)
    db = client["gamehub"]
    return db

# =========================
# JOGADORES
# =========================
def inserir_jogador(db, nome, nickname, generos_favoritos, conquistas):
    db.jogadores.insert_one({
        "nome": nome,
        "nickname": nickname,
        "generos_favoritos": generos_favoritos,
        "conquistas": conquistas
    })

def buscar_jogadores(db):
    return list(db.jogadores.find())

def atualizar_nickname(db, nome, novo_nickname):
    db.jogadores.update_one({"nome": nome}, {"$set": {"nickname": novo_nickname}})

def deletar_jogador(db, nickname):
    db.jogadores.delete_one({"nickname": nickname})

# =========================
# JOGOS
# =========================
def inserir_jogo(db, titulo, generos, criador, plataformas):
    db.jogos.insert_one({
        "titulo": titulo,
        "generos": generos,
        "criador": criador,
        "plataformas": plataformas
    })

def buscar_jogos(db):
    return list(db.jogos.find())

def atualizar_titulo(db, antigo, novo):
    db.jogos.update_one({"titulo": antigo}, {"$set": {"titulo": novo}})

def deletar_jogo(db, titulo):
    db.jogos.delete_one({"titulo": titulo})

# =========================
#AVALIAÇÕES
# =========================
def inserir_avaliacao(db, jogador_id, jogo_id, nota, comentario, tags):
    db.avaliacoes.insert_one({
        "jogador_id": ObjectId(jogador_id),
        "jogo_id": ObjectId(jogo_id),
        "nota": nota,
        "comentario": comentario,
        "tags": tags
    })

def buscar_avaliacoes(db):
    return list(db.avaliacoes.find())

def atualizar_comentario(db, jogador_id, novo_comentario):
    db.avaliacoes.update_one({"jogador_id": ObjectId(jogador_id)}, {"$set": {"comentario": novo_comentario}})

def deletar_avaliacao(db, jogador_id):
    db.avaliacoes.delete_one({"jogador_id": ObjectId(jogador_id)})

# =========================
# MAIN
# =========================
def main():
    print("=== Iniciando GameHub ===")

    db = conectar()
    print(f"Banco conectado: {db.name}")

    print("Inserindo jogador...")
    inserir_jogador(db, "Shayder", "samurai", ["Ação", "RPG"], ["Primeiro Login"])
    
    print("Inserindo jogo...")
    inserir_jogo(db, "Elden Ring", ["Aventura", "Souls Like"], "From Software", ["PC", "Console"])

    jogadores = buscar_jogadores(db)
    jogos = buscar_jogos(db)

    print(f"Jogadores encontrados: {len(jogadores)}")
    for j in jogadores:
        print(j)

    print(f"Jogos encontrados: {len(jogos)}")
    for j in jogos:
        print(j)

    if not jogadores or not jogos:
        print("Não há jogadores ou jogos para criar avaliação.")
        return

    jogador_id = jogadores[0]['_id']
    jogo_id = jogos[0]['_id']

    print("Inserindo avaliação...")
    inserir_avaliacao(db, jogador_id, jogo_id, 9.5, "Gameplay excelente!", ["viciante", "bem otimizado"])

    avaliacoes = buscar_avaliacoes(db)
    print(f"Avaliações encontradas: {len(avaliacoes)}")
    for a in avaliacoes:
        print(a)
    


if __name__ == "__main__":
    main()
