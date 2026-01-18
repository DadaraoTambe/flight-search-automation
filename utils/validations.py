def validate_flights(flights, min_price, max_price):
    for flight in flights:
        assert min_price <= flight["price"] <= max_price
