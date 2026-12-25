#Question: Given a number n, print FizzBuzz if divisible 
#by both 3 and 5,Fizz if divisible by 3,Buzz if divisible by 5, otherwise print the number?



n = int(input())

# code here
if n % 3==0 and n% 5==0:
    print("FizzBuzz")
elif n%3==0:
    print("Fizz")
elif n%5==0:
    print("Buzz")
else:
    print(n)
