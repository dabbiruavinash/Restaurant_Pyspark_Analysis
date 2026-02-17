# SCENARIO 9: Sentiment Analysis on Reviews with Custom Weightage
# Analyze rating patterns with weighted sentiment

rating_analysis = ratings.alias("r") \
    .join(orders.alias("o"), col("r.order_id") == col("o.order_id")) \
    .join(restaurants.alias("rest"), col("o.restaurant_id") == col("rest.restaurant_id")) \
    .withColumn("sentiment_score",
                when(col("r.rating") >= 4.5, 1.0)
                .when(col("r.rating") >= 3.5, 0.5)
                .when(col("r.rating") >= 2.5, 0.0)
                .when(col("r.rating") >= 1.5, -0.5)
                .otherwise(-1.0)) \
    .withColumn("weighted_score", 
                col("sentiment_score") * 
                when(col("r.helpful_count") > 10, 1.5).otherwise(1.0)) \
    .groupBy(col("rest.restaurant_id"), col("rest.restaurant_name")) \
    .agg(
        avg("weighted_score").alias("avg_sentiment"),
        collect_list("r.tags").alias("common_tags"),
        sum("r.helpful_count").alias("total_helpful_votes")
    )