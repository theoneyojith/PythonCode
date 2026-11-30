text = "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum."
vowels = "aeiou"
n = 0
list = []
for char in text:
    if char in vowels:
        if char not in list: #Yeh na agar list mai koi vovel pehele se ho na, toh usko skip kar deta hai, baaki ko enter krta hai
            print(f"Found vowel: {char}")
            list.append(char)
            n += 1

print("Number of vowels in the text:", n)
print("Vowels found:", list)