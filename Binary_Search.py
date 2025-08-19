list = [2,8,16,23,72,73,74]
search_item = int(input("Give a number"))
l = 0
h = len(list)-1
while l<=h:
    m = (l+h)//2
    if search_item == list[m]:
        print("You have found the item. It is in position",m+1)
        break
    elif search_item > list[m]:
        l = m+1
    elif search_item < list[m]:
        h = m-1
else:
    print("Item has not been found")