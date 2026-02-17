# SCENARIO 1: Time-based Restaurant Availability & Menu Filtering
# Filter restaurants open at current time and available items

from pyspark.sql.functions import *
from pyspark.sql.types import *

current_time = "22:30"
current_day = "Monday"

result = restaurant.alias("r").filter(exists("operating_hours", lambda x : (x[current_day].open <= current_time) & (x[current_day].close >= current_time))) \
             .join(catalog.alias("c"), col("restaurant_id") == col("c.restaurant_id")).filter(col("c.availability")[current_day] = "available")\
             .filter(col("c.inventory_count") > 0) \
             .select("r.restaurant_name", "c.item_name", "c.price")