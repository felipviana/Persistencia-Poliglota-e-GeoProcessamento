**Aluno: Fábio Felipe Santos Viana**
**Periodo: 8**

# Projeto de Persistência Poliglota com MongoDB e SQLite e Geo-Processamento em Python com Streamlit

## Objetivo
O projeto tem como finalidade demonstrar o uso de **persistência poliglota** através da integração de dois bancos de dados:
- **SQLite**: Armazenamento de dados estruturados (tabelas).
- **MongoDB**: Armazenamento de documentos no formato JSON, incluindo informações geográficas.

Além disso, a aplicação inclui **funcionalidades de geoprocessamento** (cálculo de distâncias e consultas por proximidade) e uma **interface interativa no Streamlit** para visualização e interação com os dados.

---

## Arquitetura do Projeto

A arquitetura proposta está dividida em quatro principais camadas:

Usuário ──> Streamlit (Interface)
│
▼
┌────────────────────┐
│ Geoprocessamento │
│ (Geopy, Folium) │
└────────────────────┘
│ │
▼ ▼
┌───────────────┐ ┌───────────────┐
│ SQLite │ │ MongoDB │
│ (Relacional) │ │ (Documentos) │
└───────────────┘ └───────────────┘


- **SQLite (db_sqlite.py)**: Armazena cidades, estados e países em tabelas relacionais.  
- **MongoDB (db_mongo.py)**: Armazena locais (pontos turísticos, praças, etc.) em formato JSON com latitude/longitude.  
- **Geoprocessamento (geoprocessamento.py)**: Implementa cálculos de distância e filtragem de locais próximos.  
- **Streamlit (app.py)**: Fornece uma interface interativa para cadastro, consulta e visualização no mapa.  

---

## Estrutura de Dados

### Exemplo de documento no MongoDB:
```json
{
  "nome_local": "Praça da Independência",
  "cidade": "João Pessoa",
  "coordenadas": {
    "latitude": -7.11532,
    "longitude": -34.861
  },
  "descricao": "Ponto turístico central da cidade."
}
