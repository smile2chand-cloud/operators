print("Enter Marks Obtained in 4 Subjects:")
math = int(input("Maths: "))
english = int(input("English: "))
science = int(input("Science: "))
hindi = int(input("Hindi: "))
sume = math + english + science + hindi
print("sum of math,english,science and hindi is:", sum)
perc = (sume/400)*100
print(end="Percentage mark = ")
print(perc)