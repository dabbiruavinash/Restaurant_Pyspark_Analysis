# SCENARIO 3: Real-time Inventory Management with Concurrent Orders
# Update inventory with optimistic locking

from pyspark.sql import Row

def process_order_with_inventory_check(order_df, catalog_df):
       order_items = order_df.select(explode("items").alias("item")).select("item.item_id", "item.quantity")

       available_items = catalog_df.alias("c").join(order_items.alias("oi"), col("c.item_id") == col("oi.item_id") \
                                      .filter(col("c.inventory_count") >= col("oi.quantity")).select("c.item_id")

       if available_items.count() = order_items.count():
          update_catalog = catalog_df.alias("c").join(order_items.alias("oi"), col("c.item_id") == col("oi.item_id")) \
                                           .withColumn("new_inventory", col("c.inventory_count") - col("oi.quantity"))
                                           .withColumn("version", col("version") + 1) \
                                           .select("c.*", "new_inventory")

          return "Order Accepted", updated_catalog

       else:
          return "Order Rejected - Insufficient Inventory", catalog_df 