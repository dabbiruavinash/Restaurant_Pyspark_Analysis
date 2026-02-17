# SCENARIO 7: Complex Tax Calculation with Multiple Slabs
# Calculate taxes for orders with multiple tax slabs

tax_calculation = orders.alias("o") \
    .select("order_id", explode("items").alias("item")) \
    .join(catalog.alias("c"), col("item.item_id") == col("c.item_id")) \
    .withColumn("item_tax", 
                when(col("c.tax_slab") == "GST5", col("item.unit_price") * 0.05)
                .when(col("c.tax_slab") == "GST12", col("item.unit_price") * 0.12)
                .when(col("c.tax_slab") == "GST18", col("item.unit_price") * 0.18)
                .otherwise(col("item.unit_price") * 0.28)) \
    .groupBy("order_id") \
    .agg(
        sum("item_tax").alias("total_tax"),
        collect_list("c.tax_slab").alias("applied_slabs"),
        sum("item.quantity").alias("total_items")
    )