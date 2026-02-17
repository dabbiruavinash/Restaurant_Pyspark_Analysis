# SCENARIO 26: Cross-selling Opportunities Based on Order Context
# Generate cross-sell recommendations in real-time

cross_sell = orders.alias("o") \
    .select("order_id", explode("items").alias("item"), "order_timestamp") \
    .alias("oi") \
    .join(catalog.alias("c1"), col("oi.item.item_id") == col("c1.item_id")) \
    .join(catalog.alias("c2"), 
          (col("c1.restaurant_id") == col("c2.restaurant_id")) &
          (col("c1.item_id") != col("c2.item_id"))) \
    .groupBy("c1.item_id", "c2.item_id") \
    .agg(
        count("*").alias("co_occurrence"),
        avg(when(col("oi.item.quantity") > 1, 1).otherwise(0)).alias("bulk_buy_probability")
    ) \
    .withColumn("cross_sell_score",
                col("co_occurrence") * (1 + col("bulk_buy_probability"))) \
    .withColumn("rank",
                row_number().over(
                    Window.partitionBy("c1.item_id")
                          .orderBy(col("cross_sell_score").desc())
                )) \
    .filter(col("rank") <= 3)