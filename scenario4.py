# SCENARIO 4: Dynamic Pricing Based on Demand and Traffic
# Adjust prices based on real-time demand

def calculate_dynamic_pricing(order_df, catalog_df, time_window = 30):
       current_demand = order_df.filter(col("order_timestamp") >= (current_timestamp() - expr(f"INTERVAL {time_window} minutes"))).select(explode("items").alias("item")) \
                                         .groupBy("item.item_id") \
                                         .agg(count("*").alias("order_count"))

        priced_items = catalog_df.alias("c").join(current_demand.alias("d"), col("c.item_id") == col("d.item_id), "left")
                                  .withColumn("demand_multiplier", 
                                  when(col("order_count") > 100, 1.3)
                                  .when(col("order_count") > 50, 1.2)
                                  .when(col("order_count") > 20, 1.1).otherwise(1.0))
                                  .withColumn("dynamic_price", col("c.price") * col("demand_multiplier"))

return priced_items