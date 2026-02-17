# SCENARIO 18: Inventory Reorder Point Calculation
# Calculate optimal reorder points using historical data

inventory_analysis = orders.alias("o") \
    .select(explode("items").alias("item"), "order_timestamp") \
    .groupBy("item.item_id", window("order_timestamp", "7 days")) \
    .agg(
        sum("item.quantity").alias("weekly_demand"),
        stddev("item.quantity").alias("demand_variance")
    ) \
    .join(catalog.alias("c"), col("item_id") == col("c.item_id")) \
    .groupBy("c.item_id", "c.restaurant_id") \
    .agg(
        avg("weekly_demand").alias("avg_weekly_demand"),
        avg("demand_variance").alias("avg_variance"),
        max("c.inventory_count").alias("current_inventory"),
        min("c.inventory_count").alias("min_inventory_recorded")
    ) \
    .withColumn("safety_stock", 
                col("avg_variance") * 1.5) \
    .withColumn("reorder_point",
                col("avg_weekly_demand") + col("safety_stock")) \
    .withColumn("reorder_quantity",
                when(col("current_inventory") < col("reorder_point"),
                     col("avg_weekly_demand") * 2 - col("current_inventory"))
                .otherwise(0))