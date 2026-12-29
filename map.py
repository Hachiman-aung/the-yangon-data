import folium
import geopandas as gpd

# Load GeoJSON
gdf = gpd.read_file(
    "E:/code/the_yangon_data/Yangon_Wards/Yangon_(West)/Lanmadaw_wards.geojson")

# Initialize map
m = folium.Map(location=[16.866, 96.195], zoom_start=12)

# Add GeoJSON
folium.GeoJson(
    gdf,
    name="wards",
    tooltip=folium.GeoJsonTooltip(fields=["WARD"])
).add_to(m)

# Show map
m.save("yangon_map.html")
