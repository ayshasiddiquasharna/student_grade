count = int(input("enter total number of students(3-10): "))
total = 0 
highest = -1
lowest = 101
highest_name = " "
lowest_name = " "

for x in range(count):
    name = input("enter student name: ")
    score = int(input("enter score(0-100): "))
    total = total + score

    if score> highest:
        highest = score
        highest_name = name

    if score < lowest:
        lowest = score
        lowest_name = name

    if score >= 85:
        grade = "HD"

    elif score >= 75:
        grade = "D"

    elif score>= 65:
        grade = "C"

    elif score >= 50:
        grade = "p"

    else:
        grade = "F"

    print(name , "grade:" , grade)

average = total /count

print("average class : ", average)
print("highest score : ", highest , "by", highest_name)
print("lowest score : " , lowest ,"by", lowest_name)


