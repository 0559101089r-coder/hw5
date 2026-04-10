def reverse(nums):
    for i in range(nums, 0, -1):
        print(i)
nums = int(input('Введите число: '))
reverse(nums)





def filter (numbers):
    return [num for num in numbers if num > 10]
numbers = [12, 7, 9, 20, 3, 15]
print(filter(numbers))




def calc(n):
    return len(str(n))
number = int(input('Введите число: '))
print(calc(number))



def program():
    total = 0
    while True:
        number = int(input('Введите число (0 для выхода): '))
        if number == 0:
            break
        total += number
    return total
print(program())