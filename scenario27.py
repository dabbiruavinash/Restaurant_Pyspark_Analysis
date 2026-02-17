# SCENARIO 27: Delivery Time Prediction with ML Features (without ML)
# Feature engineering for delivery time prediction

delivery_features = delivery.alias("d") \
    .join(orders.alias("o"), col("d.order_id") == col("o.order_id")) \
    .join(locations.alias("rl"),
          (col("rl.entity_type") == "RESTAURANT") & 
          (col("rl.entity_id") == col("o.restaurant_id"))) \
    .join(locations.alias("ul"),
          (col("ul.entity_type") == "USER") & 
          (col("ul.entity_id") == col("o.user_id"))) \
    .withColumn("distance_km", 
                haversine_distance_udf(col("rl.latitude"), col("rl.longitude"),
                                      col("ul.latitude"), col("ul.longitude"))) \
    .withColumn("time_of_day", hour("o.order_timestamp")) \
    .withColumn("is_weekend", 
                dayofweek("o.order_timestamp").isin([1, 7])) \
    .withColumn("item_count", size("o.items")) \
    .withColumn("prep_time_estimate",
                calculate_prep_time_udf("o.items")) \
    .withColumn("traffic_factor",
                get_traffic_density_udf("rl.latitude", "rl.longitude",
                                       "ul.latitude", "ul.longitude",
                                       "o.order_timestamp")) \
    .withColumn("weather_factor",
                get_weather_condition_udf("rl.latitude", "rl.longitude",
                                        "o.order_timestamp")) \
    .select("d.order_id", "distance_km", "time_of_day", "is_weekend",
            "item_count", "prep_time_estimate", "traffic_factor", 
            "weather_factor", "d.actual_time")