# SCENARIO 30: Complete Order Fulfillment Pipeline with Error Handling
# End-to-end order processing pipeline

def process_order_pipeline(order_df, restaurant_df, catalog_df, 
                          promotion_df, payment_df, delivery_df):
    
    # Step 1: Validate order
    validated_orders = order_df \
        .withColumn("is_valid", 
                    when(col("restaurant_id").isin(
                        restaurant_df.filter(col("status") == "ACTIVE")
                                    .select("restaurant_id")), True)
                    .otherwise(False)) \
        .filter(col("is_valid") == True)
    
    # Step 2: Check inventory and calculate price
    priced_orders = validated_orders \
        .withColumn("item_details", 
                    process_items_udf("items", catalog_df)) \
        .withColumn("calculated_subtotal", 
                    calculate_subtotal_udf("item_details")) \
        .withColumn("price_match", 
                    col("subtotal") == col("calculated_subtotal"))
    
    # Step 3: Apply promotions
    orders_with_promo = priced_orders \
        .withColumn("best_promos", 
                    find_best_promos_udf("items", "total_amount", 
                                       "user_id", "restaurant_id", 
                                       promotion_df)) \
        .withColumn("final_amount", 
                    apply_promotions_udf("total_amount", "best_promos"))
    
    # Step 4: Process payment
    orders_with_payment = orders_with_promo \
        .join(payment_df, "order_id", "left") \
        .withColumn("payment_status", 
                    process_payment_udf("payment_id", "final_amount"))
    
    # Step 5: Assign delivery
    final_orders = orders_with_payment \
        .withColumn("delivery_details",
                    assign_delivery_udf("order_id", "restaurant_id",
                                      "user_id", delivery_df)) \
        .withColumn("order_status",
                    when(col("payment_status") == "SUCCESS", "CONFIRMED")
                    .when(col("payment_status") == "PENDING", "PAYMENT_PENDING")
                    .otherwise("FAILED"))
    
    # Step 6: Update inventory
    updated_inventory = update_inventory_udf(
        final_orders.filter(col("order_status") == "CONFIRMED"),
        catalog_df
    )
    
    return final_orders, updated_inventory