from count_digits import count_digits
from sum_of_digits import sum_digits
from reverse_number import reverse_number

num = int(input("Enter a number: "))

print("Digits:", count_digits(num))
print("Sum of digits:", sum_digits(num))

rev = reverse_number(num)
print("Reverse:", rev)

if num == rev:
    print("Palindrome: Yes")
else:
    print("Palindrome: No")

