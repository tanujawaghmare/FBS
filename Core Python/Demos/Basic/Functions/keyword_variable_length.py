def emp(**data):
    for key, val in data.items():
        print(key, ':', val)

emp(id = 101, name = 'Nishant', age = 23, add = 'Pune')