import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium

from db_sqlite import criar_tabelas, inserir_municipio, listar_municipios
from db_mongo import inserir_local, listar_locais
from geoprocessamento import locais_proximos

criar_tabelas()

st.title("Persistência Poliglota e Geoprocessamento")

menu = st.sidebar.radio("Menu", ["Cadastrar Cidade", "Cadastrar Local", "Visualizar Locais", "Consulta Geográfica"])

if menu == "Cadastrar Cidade":
    nome = st.text_input("Nome da cidade")
    estado = st.text_input("Estado")
    pais = st.text_input("País")
    if st.button("Salvar Cidade"):
        inserir_municipio(nome, estado, pais)
        st.success("Cidade cadastrada!")

elif menu == "Cadastrar Local":
    nome_local = st.text_input("Nome do local")
    cidade = st.text_input("Cidade")
    latitude = st.number_input("Latitude", format="%.6f")
    longitude = st.number_input("Longitude", format="%.6f")
    descricao = st.text_area("Descrição")
    if st.button("Salvar Local"):
        inserir_local(nome_local, cidade, latitude, longitude, descricao)
        st.success("Local cadastrado!")

elif menu == "Visualizar Locais":
    cidades = listar_municipios()
    df_cidades = pd.DataFrame(cidades, columns=["ID", "Nome", "Estado", "País"])
    st.write(df_cidades)

    cidade = st.selectbox("Selecione uma cidade", df_cidades["Nome"] if not df_cidades.empty else [])
    if cidade:
        locais = listar_locais(cidade)
        if locais:
            df_locais = pd.DataFrame(locais)
            st.write(df_locais[["nome_local", "descricao"]])

            m = folium.Map(location=[-15, -47], zoom_start=4)
            for local in locais:
                lat = local["coordenadas"]["latitude"]
                lon = local["coordenadas"]["longitude"]
                folium.Marker([lat, lon], popup=local["nome_local"]).add_to(m)
            st_folium(m, width=700, height=500)

elif menu == "Consulta Geográfica":
    lat = st.number_input("Latitude de referência", format="%.6f")
    lon = st.number_input("Longitude de referência", format="%.6f")
    raio = st.slider("Raio (km)", 1, 50, 10)

    if st.button("Consultar"):
        locais = listar_locais()
        proximos = locais_proximos((lat, lon), locais, raio)
        if proximos:
            st.write(pd.DataFrame(proximos)[["nome_local", "cidade", "distancia_km"]])
        else:
            st.warning("Nenhum local encontrado no raio informado.")
