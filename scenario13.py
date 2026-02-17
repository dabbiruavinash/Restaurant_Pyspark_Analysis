# SCENARIO 13: Complex Menu Item Pairing Analysis
# Find frequently ordered item combinations
 
from pyspark.sql.functions import collect_set, sort_array

item_pairs = orders.select("order_id", explode("items").alias("item")) \
    .select("order_id", "item.item_id") \
    .groupBy("order_id") \
    .agg(collect_set("item_id").alias("items_in_order")) \
    .filter(size("items_in_order") > 1) \
    .select("order_id", 
            explode(expr("transform(slice(items_in_order, 1, size(items_in_order)-1), " +
                        "x -> transform(slice(items_in_order, position(items_in_order, x)+1, " +
                        "size(items_in_order)), y -> array(x, y)))")).alias("pairs")) \
    .select(explode("pairs").alias("item_pair")) \
    .groupBy("item_pair") \
    .agg(count("*").alias("pair_frequency")) \
    .orderBy(col("pair_frequency").desc())

