# SCENARIO 20: Delivery Route Optimization with Multiple Stops
# Optimize delivery routes for multiple orders

from pyspark.sql.functions import pandas_udf
import pandas as pd
import numpy as np

@pandas_udf("array<double>")
def optimize_route(lats: pd.Series, lons: pd.Series) -> pd.Series:
    # Implement traveling salesman solution
    def calculate_optimal_order(lat_array, lon_array):
        points = list(zip(lat_array, lon_array))
        n = len(points)
        if n <= 2:
            return list(range(n))
        
        # Simple nearest neighbor heuristic
        unvisited = set(range(1, n))
        route = [0]
        current = 0
        
        while unvisited:
            next_point = min(unvisited, 
                           key=lambda x: geodesic(points[current], points[x]).km)
            route.append(next_point)
            unvisited.remove(next_point)
            current = next_point
        
        return route
    
    return pd.Series([calculate_optimal_order(lat, lon) 
                     for lat, lon in zip(lats, lons)])

optimized_route = delivery_orders \
    .groupBy("delivery_partner_id") \
    .agg(collect_list("latitude").alias("latitudes"),
         collect_list("longitude").alias("longitudes")) \
    .withColumn("optimal_order", 
                optimize_route("latitudes", "longitudes"))