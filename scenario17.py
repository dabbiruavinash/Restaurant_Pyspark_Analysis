# SCENARIO 17: Real-time Menu Optimization Based on Weather
# Adjust menu recommendations based on weather conditions

from pyspark.sql.functions import from_json

weather_impact = orders.alias("o") \
    .join(locations.alias("l"),
          (col("l.entity_type") == "USER") & 
          (col("l.entity_id") == col("o.user_id"))) \
    .withColumn("weather_data", 
                get_weather_udf(col("l.latitude"), col("l.longitude"), 
                               col("o.order_timestamp"))) \
    .select("o.*", "weather_data.temperature", "weather_data.condition") \
    .withColumn("item_exploded", explode("items")) \
    .join(catalog.alias("c"), col("item_exploded.item_id") == col("c.item_id")) \
    .groupBy("weather_data.condition", "c.category") \
    .agg(
        count("*").alias("order_count"),
        avg("item_exploded.quantity").alias("avg_quantity")
    ) \
    .withColumn("weather_multiplier",
                when(col("condition") == "Rainy", 
                     when(col("category") == "Soups", 1.5)
                     .when(col("category") == "Beverages", 0.7)
                     .otherwise(1.0))
                .when(col("condition") == "Hot", 
                     when(col("category") == "Ice Cream", 2.0)
                     .when(col("category") == "Hot Drinks", 0.3)
                     .otherwise(1.0))
                .otherwise(1.0))