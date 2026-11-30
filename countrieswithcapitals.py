def something(countries, country):
    capital = countries.get(country)
    print("capital : ", capital)

countries = {"India": "Delhi",
             "Pakistan": "Lahore",
             "Japan": "Tokyo",
             "China": "Beijing",
             "Russia": "Moscow"
             }
keys = countries.keys()
print("Countries: ",keys)
values = countries.values()
print("Capitals: ",values)

something(countries,"India")