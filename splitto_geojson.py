import pandas as pd
import geopandas as gpd
from shapely import wkt
import os

# -----------------------------
# 1️⃣ Load CSV
# -----------------------------
csv_file = "ygn.csv"  # replace with your CSV path
df = pd.read_csv(csv_file)

# -----------------------------
# 2️⃣ Map CSV columns
# -----------------------------
geometry_col = 'the_geom'  # column with MULTIPOLYGON WKT
region_col = 'ST'          # State/Region
district_col = 'DT'        # District/Zone (North, West, etc.)
township_col = 'TS'        # Township code (or TOWN for names)
ward_col = 'WARD'          # Ward name

# -----------------------------
# 3️⃣ Convert WKT to geometry
# -----------------------------
df['geometry'] = df[geometry_col].apply(wkt.loads)

# -----------------------------
# 4️⃣ Filter only Yangon Region
# -----------------------------
df_ygn = df[df[region_col] == "Yangon"]

# -----------------------------
# 5️⃣ Create GeoDataFrame
# -----------------------------
gdf = gpd.GeoDataFrame(df_ygn, geometry='geometry', crs="EPSG:4326")

# -----------------------------
# 6️⃣ Create folders for each district
# -----------------------------
output_base = "Yangon_Wards"
os.makedirs(output_base, exist_ok=True)

districts = gdf[district_col].unique()

for district in districts:
    district_gdf = gdf[gdf[district_col] == district]
    district_folder = os.path.join(output_base, district.replace(" ", "_"))
    os.makedirs(district_folder, exist_ok=True)

    # Group by township
    townships = district_gdf[township_col].unique()
    for township in townships:
        township_gdf = district_gdf[district_gdf[township_col] == township]
        # Save GeoJSON per township
        output_file = os.path.join(
            district_folder, f"{township.replace(' ', '_')}_wards.geojson")
        township_gdf.to_file(output_file, driver="GeoJSON")
        print(f"Saved: {output_file}")

print("✅ All Yangon wards GeoJSON files generated!")
