# SCENARIO 24: User Segmentation for Targeted Campaigns
# Complex user segmentation using multiple criteria

user_segments = orders.alias("o") \
    .join(ratings.alias("r"), col("o.order_id") == col("r.order_id"), "left") \
    .join(locations.alias("l"),
          (col("l.entity_type") == "USER") & 
          (col("l.entity_id") == col("o.user_id"))) \
    .groupBy("o.user_id") \
    .agg(
        count("o.order_id").alias("total_orders"),
        sum("o.total_amount").alias("total_spent"),
        avg("o.total_amount").alias("avg_order_value"),
        collect_set("o.restaurant_id").alias("restaurants_ordered"),
        avg(when(col("r.entity_type") == "RESTAURANT", col("r.rating"))).alias("avg_rating_given"),
        last("l.city").alias("city"),
        last("l.pincode").alias("pincode")
    ) \
    .withColumn("segment",
                when(col("total_orders") > 20, "VIP")
                .when(col("total_orders") > 10, "FREQUENT")
                .when(col("total_orders") > 5, "REGULAR")
                .when(col("total_orders") > 2, "OCCASIONAL")
                .otherwise("NEW")) \
    .withColumn("diet_preference",
                when(avg_rating_given_udf("avg_rating_given") > 4, "FOODIE")
                .otherwise("CASUAL"))