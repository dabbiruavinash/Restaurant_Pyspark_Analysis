# SCENARIO 12: Real-time Order Tracking with ETA Updates
# Update ETA based on live tracking data

eta_updates = delivery.alias("d") \
    .select("delivery_id", "order_id", explode("tracking_points").alias("track")) \
    .withColumn("current_speed", calculate_speed_udf(
        lag("track.latitude").over(Window.partitionBy("delivery_id").orderBy("track.timestamp")),
        lag("track.longitude").over(Window.partitionBy("delivery_id").orderBy("track.timestamp")),
        "track.latitude", "track.longitude",
        lag("track.timestamp").over(Window.partitionBy("delivery_id").orderBy("track.timestamp")),
        "track.timestamp"
    )) \
    .withColumn("time_to_destination", 
                when(col("current_speed") > 0,
                     col("d.distance_km") / col("current_speed") * 60)
                .otherwise(col("d.estimated_time"))) \
    .groupBy("order_id") \
    .agg(last("time_to_destination").alias("updated_eta"))