#Ex_1
# n = 25
for n in range(1, 26):
    print(n)

#Ex_2
n = 10
for _ in range(20):
    print(n)

#Ex_3
var = 0
for item in range(1, 8):
    if item % 2 == 0:
        var += item
print(var)

#Ex_4
var = 1
for item in range(1, 8):
    if item % 2 == 0:
        var *= item

print(var)

#Ex_5
n = int(input("Введите число N: "))

factorial = 1
i = 1

if n < 0:
    print("Факториал отрицательного числа не определен.")
elif n == 0:
    print("Факториал 0 равен 1")
else:
    while i <= n:
        factorial = factorial * i
        i += 1
    print("Факториал числа:", n, "равен", factorial)

#Ex_6
list = [1, 4, 9, 16, 25]
n = 9
print("Числа меньше", n, ":")
for num in list:
    if num < n:
        print(num)

#Ex_7
n = 111
sum_of_digits = 0
for digit in str(n):
    sum_of_digits += int(digit)
print(sum_of_digits)

#Ex_8
N = 19472
min_digit = 9
temp_N = abs(N)

if temp_N == 0:
    min_digit = 0
else:
    while temp_N > 0:
        digit = temp_N % 10
        if digit < min_digit:
            min_digit = digit
        temp_N //= 10

print( min_digit)

#Ex_9
text = "самый  , большой, проект  ,   в мире."
words = [word.strip() for word in text.split(',')]
new_text = ", ".join(words)
print(new_text)

#Ex_10
n = int(input("введите число:"))
i = 1
while i <= n:
    last_two = i % 100

    if 11 <= last_two <= 14:
        word = "коров"
    else:
        last_digit = i % 10
        if last_digit == 1:
            word = "корова"
        elif 2 <= last_digit <= 4:
            word = "коровы"
        else:
            word = "коров"
    print("на лугу", i, word)
    i += 1


#hello world string