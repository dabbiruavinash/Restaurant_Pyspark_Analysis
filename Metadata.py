# Restaurant Entity

restaurant_schema = StructType([
    StructField("restaurant_id", StringType()),
    StructField("restaurant_name", StringType()),
    StructField("cuisine_type", ArrayType(StringType())),
    StructField("owner_name", StringType()),
    StructField("contact_number", StringType()),
    StructField("email", StringType()),
    StructField("gst_number", StringType()),
    StructField("fssai_license", StringType()),
    StructField("bank_details", MapType(StringType(), StringType())),
    StructField("operating_hours", MapType(StringType(), StructType([
        StructField("open", StringType()),
        StructField("close", StringType())
    ]))),
    StructField("status", StringType()),
    StructField("created_date", TimestampType()),
    StructField("updated_date", TimestampType())
])

# Catalog Entity

catalog_schema = StructType([
    StructField("item_id", StringType()),
    StructField("restaurant_id", StringType()),
    StructField("item_name", StringType()),
    StructField("description", StringType()),
    StructField("category", StringType()),
    StructField("subcategory", StringType()),
    StructField("price", DecimalType(10,2)),
    StructField("tax_slab", StringType()),
    StructField("is_veg", BooleanType()),
    StructField("ingredients", ArrayType(StringType())),
    StructField("allergens", ArrayType(StringType())),
    StructField("nutritional_info", MapType(StringType(), StringType())),
    StructField("add_ons", ArrayType(StructType([
        StructField("addon_id", StringType()),
        StructField("addon_name", StringType()),
        StructField("price", DecimalType(10,2))
    ]))),
    StructField("availability", MapType(StringType(), StringType())),
    StructField("inventory_count", IntegerType()),
    StructField("status", StringType())
])

# Promotion Entity

promotion_schema = StructType([
    StructField("promo_id", StringType()),
    StructField("promo_code", StringType()),
    StructField("promo_type", StringType()),  # PERCENTAGE, FLAT, BOGO, FREEBIE
    StructField("discount_value", DecimalType(5,2)),
    StructField("max_discount", DecimalType(10,2)),
    StructField("min_order_value", DecimalType(10,2)),
    StructField("applicable_on", ArrayType(StringType())),  # ITEMS, CATEGORY, RESTAURANT, DELIVERY
    StructField("applicable_ids", ArrayType(StringType())),
    StructField("user_segment", MapType(StringType(), ArrayType(StringType()))),
    StructField("valid_from", TimestampType()),
    StructField("valid_to", TimestampType()),
    StructField("usage_limit_per_user", IntegerType()),
    StructField("total_usage_limit", IntegerType()),
    StructField("stackable", BooleanType()),
    StructField("conditions", MapType(StringType(), StringType()))
])

# Order Entity

order_schema = StructType([
    StructField("order_id", StringType()),
    StructField("restaurant_id", StringType()),
    StructField("user_id", StringType()),
    StructField("order_timestamp", TimestampType()),
    StructField("items", ArrayType(StructType([
        StructField("item_id", StringType()),
        StructField("quantity", IntegerType()),
        StructField("unit_price", DecimalType(10,2)),
        StructField("add_ons", ArrayType(StructType([
            StructField("addon_id", StringType()),
            StructField("price", DecimalType(10,2))
        ]))),
        StructField("special_instructions", StringType())
    ]))),
    StructField("subtotal", DecimalType(10,2)),
    StructField("tax_details", MapType(StringType(), DecimalType(10,2))),
    StructField("promo_applied", ArrayType(StringType())),
    StructField("discount_amount", DecimalType(10,2)),
    StructField("delivery_charges", DecimalType(10,2)),
    StructField("packaging_charges", DecimalType(10,2)),
    StructField("total_amount", DecimalType(10,2)),
    StructField("order_status", StringType()),
    StructField("status_history", ArrayType(StructType([
        StructField("status", StringType()),
        StructField("timestamp", TimestampType())
    ]))),
    StructField("order_source", StringType()),  # APP, WEB, WALKIN
    StructField("device_info", MapType(StringType(), StringType()))
])

# Location Entity

location_schema = StructType([
    StructField("location_id", StringType()),
    StructField("entity_type", StringType()),  # RESTAURANT, USER, DELIVERY_PARTNER
    StructField("entity_id", StringType()),
    StructField("address_line1", StringType()),
    StructField("address_line2", StringType()),
    StructField("landmark", StringType()),
    StructField("city", StringType()),
    StructField("state", StringType()),
    StructField("pincode", StringType()),
    StructField("country", StringType()),
    StructField("latitude", DoubleType()),
    StructField("longitude", DoubleType()),
    StructField("geo_hash", StringType()),
    StructField("delivery_zone", StringType()),
    StructField("is_default", BooleanType()),
    StructField("created_date", TimestampType())
])

# Payment Entity

payment_schema = StructType([
    StructField("payment_id", StringType()),
    StructField("order_id", StringType()),
    StructField("user_id", StringType()),
    StructField("payment_method", StringType()),  # CARD, UPI, WALLET, COD
    StructField("payment_provider", StringType()),
    StructField("amount", DecimalType(10,2)),
    StructField("transaction_id", StringType()),
    StructField("provider_reference", StringType()),
    StructField("status", StringType()),
    StructField("payment_timestamp", TimestampType()),
    StructField("refund_details", ArrayType(StructType([
        StructField("refund_id", StringType()),
        StructField("amount", DecimalType(10,2)),
        StructField("reason", StringType()),
        StructField("status", StringType()),
        StructField("timestamp", TimestampType())
    ]))),
    StructField("gateway_response", MapType(StringType(), StringType())),
    StructField("metadata", MapType(StringType(), StringType()))
])

# Delivery Entity

delivery_schema = StructType([
    StructField("delivery_id", StringType()),
    StructField("order_id", StringType()),
    StructField("partner_id", StringType()),
    StructField("assigned_timestamp", TimestampType()),
    StructField("pickup_timestamp", TimestampType()),
    StructField("drop_timestamp", TimestampType()),
    StructField("estimated_time", IntegerType()),
    StructField("actual_time", IntegerType()),
    StructField("distance_km", DoubleType()),
    StructField("delivery_fee", DecimalType(10,2)),
    StructField("partner_tip", DecimalType(10,2)),
    StructField("route_polyline", StringType()),
    StructField("tracking_points", ArrayType(StructType([
        StructField("timestamp", TimestampType()),
        StructField("latitude", DoubleType()),
        StructField("longitude", DoubleType()),
        StructField("status", StringType())
    ]))),
    StructField("delivery_status", StringType()),
    StructField("issue_reported", MapType(StringType(), StringType()))
])

# Rating Entity

rating_schema = StructType([
    StructField("rating_id", StringType()),
    StructField("order_id", StringType()),
    StructField("user_id", StringType()),
    StructField("entity_type", StringType()),  # RESTAURANT, DELIVERY, ITEM
    StructField("entity_id", StringType()),
    StructField("rating", DoubleType()),
    StructField("review_text", StringType()),
    StructField("tags", ArrayType(StringType())),
    StructField("photos", ArrayType(StringType())),
    StructField("rating_timestamp", TimestampType()),
    StructField("helpful_count", IntegerType()),
    StructField("reported_count", IntegerType()),
    StructField("restaurant_response", StructType([
        StructField("response_text", StringType()),
        StructField("response_timestamp", TimestampType())
    ])),
    StructField("metadata", MapType(StringType(), StringType()))
])