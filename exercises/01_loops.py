"""
TODO:
1. Print numbers from 1 to 10
2. Print even numbers from 1 to 20
3. Calculate the sum of numbers from 1 to 100
4. Print the multiplication table of 5

"""
for i in range(1, 10):
    print(i)

num =1
while num <=20:
    if num % 2 == 0:
        print("Even number: ", num)
    num += 1


num =1
sum = 0
while num <=100:
    sum += num
    num += 1
print(sum)

#print multiplication table of 5
num =5
i =1
while i <=5:
    if num % i == 0:
        print( " " , num)
        print(i, num/i)
        i+=1



