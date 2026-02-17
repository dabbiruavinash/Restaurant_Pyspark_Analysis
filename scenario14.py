# SCENARIO 14: Dynamic Tax Slab Based on Location and Item Type
# Apply location-specific tax rules

location_tax = orders.alias("o") \
    .join(locations.alias("l"), 
          (col("l.entity_type") == "USER") & 
          (col("l.entity_id") == col("o.user_id"))) \
    .select("o.order_id", "o.items", "l.city", "l.state") \
    .withColumn("item_exploded", explode("items")) \
    .join(catalog.alias("c"), col("item_exploded.item_id") == col("c.item_id")) \
    .withColumn("state_tax", 
                when(col("l.state") == "Maharashtra", 
                     when(col("c.is_veg") == True, 0.05).otherwise(0.08))
                .when(col("l.state") == "Karnataka",
                     when(col("c.category") == "Beverages", 0.12).otherwise(0.06))
                .otherwise(0.18)) \
    .withColumn("city_cess",
                when(col("l.city") == "Mumbai", 0.02)
                .when(col("l.city") == "Bengaluru", 0.01)
                .otherwise(0)) \
    .withColumn("total_tax_rate", col("state_tax") + col("city_cess"))

