#ПЕРВОЕ ЗАДАНИЕ
UserData = {
    'name': 'Rayna',
    'password': 'GSG123GSG',
    'age': 15
}
print(UserData)

UserData['password'] = 'SGS123SGS'
print(UserData)
UserData['city'] = 'Osh'
print(UserData)
del UserData['age']
print(UserData)

#Это мой реальный пароль, не взламывайТе пожалуйста
#ВТОРОЕ ЗАДАНИЕ
product = {
    "яблоко": "100 сом",
    "мандарин": "150 сом",
    "киви": "250 сом"
}
print(product)

kiwi_value = product.pop("киви")

print(f'Удалено: {kiwi_value}')
print(f'Обновлено: {product}')


#ТРЕТЬЕ ЗАДАНИЕ
a = {1, 2, 3, 4, 5}
b = {5, 5, 6, 7, 8}

print(a | b)
print(a & b) 
print(a - b) 
print(a ^ b) 


#ЧЕТВЕРТОЕ ЗАДАНИЕ
names = {"Айдеми", "Фаризат", "Асия", "Алина", "Айдеми", "Раяна"}
print(names) #при множестве не может быть дубликатов
names.add("Мухсина")
print(names)
print('Фаризат' in names)
names.remove("Раяна")
