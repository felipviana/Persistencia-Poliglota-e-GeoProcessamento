from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["geo_db"]
colecao = db["locais"]

def inserir_local(nome, municipio, latitude, longitude, descricao):
    documento = {
        "nome": nome,
        "municipio": municipio,
        "coordenadas": {
            "latitude": latitude,
            "longitude": longitude
        },
        "descricao": descricao
    }
    colecao.insert_one(documento)

def listar_locais(municipio=None):
    if municipio:
        return list(colecao.find({"municipio": municipio}))
    return list(colecao.find())
