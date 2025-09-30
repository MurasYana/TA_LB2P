print("Введіть масив:")
array = []    #масив
for i in input().split():
    number = int(i)      # Перетворюємо рядок у ціле число
    array.append(number) #додаємо у масив
print("Яке значення хочете знайти: ")
find = int(input())
found = False
for i in range(len(array)):
    if array[i] == find:
        print("Значення ", find, " знайдено за індексом ", i )
        found = True
        break

if not found:
    print("Значення ", find, " не знайдено")

#Бінарний пошук
left = 0
right = len(array) - 1
found2 = False
array.sort()
print("Посортований масив перед пошуком: ", array)
while left <= right:
    average = (left + right) // 2  # цілочисленне ділення 
    if array[average] == find:
        print("Елемент", find, " знайдено за індексом: ", average)
        found2 = True
        break
    elif array[average] < find:
        left = average + 1  # шукаємо справа
    else:
        right = average - 1  # шукаємо зліва

if not found2:
    print("Елемент ", find, " не знайдено")
    

    
#Сортування бульбашкою
print("Введіть масив для сортування бульбашкою") #сортування у порядку спадання
array2 = []
for i in input().split():
    number = int(i)
    array2.append(number)
length2 = len(array2)      #довжина масиву
for i in range(length2):
    for j in range(0, length2 - i - 1):  
        if array2[j] < array2[j + 1]:
            array2[j], array2[j + 1] = array2[j + 1], array2[j]

print("Посортований масиву методом бульбашки: ", array2)

#Сортування вибором
print("Введіть масив для сортування вибором")
array3 = []
for i in input().split():
    number = int(i)
    array3.append(number)
    
length3 = len(array3)
for i in range(length3):
    minIndex = i  
    for j in range(i + 1, length3):
        if array3[j] > array3[minIndex]:
            minIndex = j
    array3[i], array3[minIndex] = array3[minIndex], array3[i]
    
print("Посортований масиву методом вибору", array3)



