from geopy.distance import geodesic

def calcular_distancia(coord1, coord2):
    return geodesic(coord1, coord2).kilometers

def locais_proximos(coord_ref, locais, raio_km=10):
    proximos = []
    for local in locais:
        coord_local = (
            local["coordenadas"]["latitude"],
            local["coordenadas"]["longitude"]
        )
        distancia = calcular_distancia(coord_ref, coord_local)
        if distancia <= raio_km:
            local["distancia_km"] = round(distancia, 2)
            proximos.append(local)
    return proximos
