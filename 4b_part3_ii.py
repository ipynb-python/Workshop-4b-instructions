stock_levels = { "S": 10, "M": 23, "L": 17 }
print("number bikes in stock")
for key, value in stock_levels.items():
    print(key, value)
total = sum(stock_levels.values())
print("total", total)