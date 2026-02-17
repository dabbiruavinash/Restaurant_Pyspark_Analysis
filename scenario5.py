# SCENARIO 5: Geospatial Delivery Zone Optimization
# Assign orders to optimal delivery zones

from pyspark.sql.functions import udf
from geopy.distance import geodesic

def calculate_zone(lat, lon):
    # Complex zone calculation logic
    zones = {
        "Zone A": [(19.0760, 72.8777), (19.1760, 72.9777)],  # Bounding box
        "Zone B": [(19.2760, 72.8777), (19.3760, 72.9777)]
    }
    
    for zone_name, bounds in zones.items():
        if bounds[0][0] <= lat <= bounds[1][0] and bounds[0][1] <= lon <= bounds[1][1]:
            return zone_name
    return "Outer Zone"

zone_udf = udf(calculate_zone, StringType())

optimized_delivery = locations.filter(col("entity_type") == "RESTAURANT") \
    .withColumn("delivery_zone", zone_udf(col("latitude"), col("longitude"))) \
    .groupBy("delivery_zone") \
    .agg(collect_list("entity_id").alias("restaurants_in_zone"))