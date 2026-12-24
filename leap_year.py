 # Question: Given an integer n representing a year,
 # Check whether it is a leap year.
 # Aleap year is divisible by 400 or divisible by 4
 # but not by 100.
n=int(input())
# sample input: 2024
# sample output:true
if n % 400 == 0 or  n % 4 == 0 and n % 100 != 0:
    print("true")
else:
    print("false")
