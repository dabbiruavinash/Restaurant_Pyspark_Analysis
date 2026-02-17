# SCENARIO 10: Time Series Analysis for Order Forecasting
# Predict order volume using window functions and time series

from pyspark.sql.window import Window

order_forecast = orders \
    .withColumn("order_hour", hour("order_timestamp")) \
    .withColumn("order_date", to_date("order_timestamp")) \
    .withColumn("day_of_week", date_format("order_timestamp", "E")) \
    .groupBy("restaurant_id", "order_date", "order_hour", "day_of_week") \
    .agg(count("order_id").alias("order_volume")) \
    .withColumn("moving_avg_7d", 
                avg("order_volume").over(
                    Window.partitionBy("restaurant_id", "order_hour")
                           .orderBy("order_date")
                           .rowsBetween(-7, -1)
                )) \
    .withColumn("seasonal_factor",
                when(col("day_of_week").isin(["Sat", "Sun"]), 1.5)
                .when(col("order_hour").between(18, 21), 1.3)
                .otherwise(1.0)) \
    .withColumn("forecasted_volume", 
                col("moving_avg_7d") * col("seasonal_factor"))