
num_list = [11,23,25,45,67,92,95]
div_by_5 = []
for i in num_list:
    if i % 5 == 0:
        print(f" 5 joh hai voh {i} ko divide krta hai broo")
        div_by_5.append(i)
print(f"Numbers divisible by 5 {div_by_5} from list {num_list}")

nlist = [1,1,2,2,2,3,4,5,5,5,6,7,8,9,9,9]
unique_list = list(set(nlist))              #Set unique values ko store karta hai miya
print(unique_list)