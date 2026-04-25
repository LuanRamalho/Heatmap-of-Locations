import folium
from folium.plugins import HeatMap

# Usamos o tile da Esri, que padroniza os nomes dos países em inglês
m = folium.Map(
    location=[20, 0], 
    zoom_start=2, 
    tiles='https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}',
    attr='Tiles &copy; Esri &mdash; Source: Esri, DeLorme, NAVTEQ, USGS, Intermap, iPC, and the GIS Community'
)

# Coordenadas
data = [
    [28.6139, 77.2090],
    [19.0760, 72.8777],
    [51.5074, -0.1278],
    [40.7128, -74.0060]
]

# Adicionamos o HeatMap com um raio um pouco maior para destacar no mapa colorido
HeatMap(data, radius=18, blur=15).add_to(m)

# Salva o arquivo
m.save("heatmap.html")