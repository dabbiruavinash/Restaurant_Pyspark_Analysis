# SCENARIO 2: Complex Promotion Stacking with Conditional Logic
# Apply best possible promotion combination for an order

def calculate_best_promo(order_items, subtotal, user_id, restaurant_id):
       eligible_promo = promotions.filter(
       col("valid_from") <= current_timestamp()) & (col("valid_to") >= current_timestamp()) & 
       (array_contains(col("applicable_ids"), restaurant_id) | array_contains(col("applicable_on"), lit("ALL"))) & (col("min_order_value") <= subtotal)).collect()

best_discount = 0
applied_promos = [ ]

# Try all combinations of stackable promos
for i in range(1, len(eligible_promos) + 1):
      for combo in combination(eligible_promos, i):
            if all([p.stackable for p in combo]):
               total_discount = sum([calculate_discount(p, order_items, subtotal) for p in combo])
               if total_discount > best_discount:
                  best_discount = total_discount
                  applied_promos = [p.promo_code for p in combo]

return applied_promos, best_discount