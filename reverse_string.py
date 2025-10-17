def reverseword(c):
    list1 = list(c)
    resultlist = []
    for i in list1:
        resultlist.insert(0, i)
    return ''.join(resultlist)


print(reverseword('umbrella'))