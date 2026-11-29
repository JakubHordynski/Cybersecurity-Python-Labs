number = input("Enter a number: ")

def check_privilege(privilege):
    if privilege == "0":
        return '---'
    elif privilege == "1":
        return '--x'
    elif privilege == "2":
        return '-w-'
    elif privilege == "3":
        return '-wx'
    elif privilege == "4":
        return 'r--'
    elif privilege == "5":
        return 'r-x'
    elif privilege == "6":
        return 'rw-'
    elif privilege == "7":
        return 'rwx'

Full = ''
k=0
list = ['0', '1', '2', '3', '4', '5', '6', '7']
if len(number) == 3:
    for i in number:
        if i in list:
            Full += check_privilege(i)
            if k == 0:
                print("Owner: ", check_privilege(i))
            elif k == 1:
                print("Group: ", check_privilege(i))
            elif k == 2:
                print("Other: ", check_privilege(i))
            k += 1
        else:
            print("Bad Input")
            break
else:
    print("Bad Input")

print("Together: ", Full)

