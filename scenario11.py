# SCENARIO 11: Cross-Restaurant Menu Recommendations
# Generate recommendations based on user order history

from pyspark.ml.feature import StringIndexer
from pyspark.sql.functions import collect_list, struct

user_preferences = orders.alias("o") \
    .select("user_id", explode("items").alias("item")) \
    .join(catalog.alias("c"), col("item.item_id") == col("c.item_id")) \
    .groupBy("user_id") \
    .agg(
        collect_list("c.cuisine_type").alias("preferred_cuisines"),
        collect_list("c.category").alias("preferred_categories"),
        avg("item.unit_price").alias("avg_order_value")
    )

# Find similar users using set operations
similar_users = user_preferences.alias("u1") \
    .join(user_preferences.alias("u2"), col("u1.user_id") != col("u2.user_id")) \
    .withColumn("cuisine_overlap", 
                size(array_intersect("u1.preferred_cuisines", "u2.preferred_cuisines"))) \
    .withColumn("category_overlap",
                size(array_intersect("u1.preferred_categories", "u2.preferred_categories"))) \
    .filter(col("cuisine_overlap") > 2) \
    .select("u1.user_id", "u2.user_id", "cuisine_overlap", "category_overlap")