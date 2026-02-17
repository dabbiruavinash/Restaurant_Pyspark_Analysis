# SCENARIO 29: Dynamic Pricing for Delivery Based on Multiple Factors
# Calculate dynamic delivery charges

delivery_pricing = orders.alias("o") \
    .join(locations.alias("rl"),
          (col("rl.entity_type") == "RESTAURANT") & 
          (col("rl.entity_id") == col("o.restaurant_id"))) \
    .join(locations.alias("ul"),
          (col("ul.entity_type") == "USER") & 
          (col("ul.entity_id") == col("o.user_id"))) \
    .withColumn("distance_km", 
                haversine_distance_udf(col("rl.latitude"), col("rl.longitude"),
                                      col("ul.latitude"), col("ul.longitude"))) \
    .withColumn("demand_multiplier",
                get_current_demand_udf("o.restaurant_id", 
                                      current_timestamp())) \
    .withColumn("time_multiplier",
                when(hour("o.order_timestamp").between(22, 23), 1.5)
                .when(hour("o.order_timestamp").between(12, 14), 1.2)
                .when(hour("o.order_timestamp").between(19, 21), 1.3)
                .otherwise(1.0)) \
    .withColumn("weather_multiplier",
                get_weather_factor_udf("ul.latitude", "ul.longitude",
                                      "o.order_timestamp")) \
    .withColumn("base_delivery_charge",
                when(col("distance_km") <= 3, 30)
                .when(col("distance_km") <= 6, 50)
                .otherwise(30 + (col("distance_km") - 3) * 10)) \
    .withColumn("final_delivery_charge",
                col("base_delivery_charge") * 
                col("demand_multiplier") * 
                col("time_multiplier") * 
                col("weather_multiplier"))