nums = [5, 10, 15, 20, 25]
print(nums)
nums.append(30)
print(nums)
nums.insert(1, 7)
print(nums)
nums.remove(10)
print(nums)

numbers = [10, 3, 7, 1, 9]
numbers.sort()
print(numbers)
numbers.reverse()
print(numbers)
max_number = max(numbers)
print(max_number)
list_length = len(numbers)
print(list_length)

names = ['Nurbolot', 'Adilet', 'Islam', 'Adilet']
print(names)
names.append('Daniel')
print(names)
names.insert(2, 'Azamat')
print(names)
names.remove('Daniel')
print(names)
names.pop(1)
print(names)

cars = ["BMW", "Audi", "Tesla", "Lexus"]
cars.insert(0, "Mercedes")
print(cars)
cars.remove("Tesla")
print(cars)
cars.sort()
print(cars)

cities = ("Иссык-Куль","Париж","Токио", "Москва")
print(cities)
first_city = cities[0]
print(first_city)
last_city = cities[-1]
print(last_city)
tuple_length = len(cities)
print(tuple_length)

nums = (5, 10, 15, 20)
nums_list = list(nums)
nums_list.append(25)
nums_tuple = tuple(nums_list)
print(nums_tuple)