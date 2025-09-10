import pandas as pd
import geopandas as gpd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error
import matplotlib.pyplot as plt
import numpy as np
from shapely.geometry import Point
import contextily as ctx

# Generate synthetic data
np.random.seed(42)
n_samples = 100

# Create synthetic house data
data = {
    'price': np.random.randint(100000, 500000, n_samples),
    'size': np.random.randint(500, 2000, n_samples),
    'bedrooms': np.random.randint(1, 5, n_samples),
    'distance_to_city_center': np.random.randint(1, 10, n_samples), # km
    'num_schools_nearby': np.random.randint(0, 5, n_samples)
}
df = pd.DataFrame(data)

# Create synthetic spatial data (coordinates)
latitude = np.random.uniform(34.0, 34.1, n_samples)
longitude = np.random.uniform(-118.3, -118.2, n_samples)
geometry = [Point(xy) for xy in zip(longitude, latitude)]
gdf = gpd.GeoDataFrame(df, geometry=geometry, crs="EPSG:4326")

# Feature Engineering (example: create a combined feature)
gdf['size_per_bedroom'] = gdf['size'] / gdf['bedrooms']

# Define features (X) and target (y)
X = gdf[['size', 'bedrooms', 'distance_to_city_center', 'num_schools_nearby', 'size_per_bedroom']]
y = gdf['price']

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train a Random Forest Regressor model
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Make predictions on the test set
y_pred = model.predict(X_test)

# Evaluate the model
mse = mean_squared_error(y_test, y_pred)
print(f"Mean Squared Error: {mse}")

# Spatial Visualization (requires internet connection to fetch basemap)
gdf = gdf.to_crs(epsg=3857) # Web Mercator projection for basemap compatibility

fig, ax = plt.subplots(figsize=(10, 10))
gdf.plot(ax=ax, column='price', legend=True, markersize=50, cmap='viridis')
ctx.add_basemap(ax, source=ctx.providers.OpenStreetMap.Mapnik)
ax.set_title('House Prices with Spatial Context')
ax.set_xlabel('Longitude')
ax.set_ylabel('Latitude')
plt.show()