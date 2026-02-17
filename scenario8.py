# SCENARIO 8: Delivery Partner Assignment Optimization
# Assign delivery partners based on real-time location and load

available_partners = delivery.filter(
    col("delivery_status") == "AVAILABLE").select("partner_id", "current_location")

pending_orders = orders.filter(
    col("order_status").isin(["PREPARING", "READY"])).select("order_id", "restaurant_id")

optimal_assignment = pending_orders.alias("po") \
    .join(locations.alias("rl"), 
          (col("rl.entity_type") == "RESTAURANT") & 
          (col("rl.entity_id") == col("po.restaurant_id"))) \
    .crossJoin(available_partners.alias("dp")) \
    .join(locations.alias("pl"),
          (col("pl.entity_type") == "DELIVERY_PARTNER") & 
          (col("pl.entity_id") == col("dp.partner_id"))) \
    .withColumn("distance", calculate_distance_udf(
        col("rl.latitude"), col("rl.longitude"),
        col("pl.latitude"), col("pl.longitude"))) \
    .withColumn("load_factor", col("dp.current_load") / col("dp.max_load")) \
    .orderBy("distance", "load_factor") \
    .groupBy("po.order_id") \
    .agg(first("dp.partner_id").alias("assigned_partner"))