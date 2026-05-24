import pandas as pd
import folium

# Load dataset
df = pd.read_csv("data/sales_location_data.csv")

print("Sales Location Dataset:")
print(df)

# -----------------------------
# Identify business expansion opportunities
# -----------------------------
expansion_areas = df[
    (df["DemandLevel"] == "High") &
    (df["StorePresence"] == "Low")
]

print("\nRecommended Expansion Areas:")
print(expansion_areas)

# -----------------------------
# Create interactive map
# -----------------------------
india_map = folium.Map(location=[20.5937, 78.9629], zoom_start=5)

# Add markers
for index, row in df.iterrows():
    popup_text = f"""
    City: {row['City']}<br>
    Sales: {row['Sales']}<br>
    Demand: {row['DemandLevel']}<br>
    Store Presence: {row['StorePresence']}
    """

    folium.Marker(
        location=[row['Latitude'], row['Longitude']],
        popup=popup_text
    ).add_to(india_map)

# Save map
india_map.save("output/business_expansion_map.html")

# -----------------------------
# Generate report
# -----------------------------
report = f"""
Geospatial Data Analysis Report
--------------------------------

Recommended Expansion Areas:

{expansion_areas}

Insights:
1. Hyderabad shows high demand with low store presence.
2. Additional stores may improve business growth in these regions.
3. Regions with high sales indicate strong customer engagement.

Suggestions:
- Open new branches in high-demand areas
- Increase marketing in medium-demand cities
- Improve store accessibility
"""

with open("output/business_expansion_report.txt", "w") as file:
    file.write(report)

print("\nMap and report generated successfully!")