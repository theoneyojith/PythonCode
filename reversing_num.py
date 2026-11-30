num = 123454321
og_num = num
rev_num = 0
while num > 0:
    digit = num%10
    rev_num = rev_num*10 + digit
    num = num//10
print(rev_num)

if og_num == rev_num:
    print("It is palindrome")
else:
    print("It is not a palindrome")