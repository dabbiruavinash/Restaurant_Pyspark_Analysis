# SCENARIO 25: Real-time Menu Availability Based on Ingredients
# Dynamically update menu based on ingredient availability

ingredient_availability = catalog.alias("c") \
    .withColumn("ingredient", explode("ingredients")) \
    .join(inventory.alias("i"), col("ingredient") == col("i.ingredient_name")) \
    .groupBy("c.item_id") \
    .agg(
        collect_list(when(col("i.quantity") <= col("i.threshold"), 
                         col("ingredient"))).alias("low_stock_ingredients"),
        min(col("i.quantity") / col("i.threshold")).alias("min_stock_ratio")
    ) \
    .withColumn("availability_status",
                when(size("low_stock_ingredients") > 0, "LIMITED")
                .when(col("min_stock_ratio") < 0.2, "OUT_OF_STOCK")
                .otherwise("AVAILABLE")) \
    .join(catalog.alias("c"), "item_id") \
    .withColumn("updated_menu_item",
                struct(
                    col("c.*"),
                    col("availability_status").alias("dynamic_availability")
                ))