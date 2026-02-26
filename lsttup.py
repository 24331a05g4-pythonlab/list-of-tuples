entries = int(input("Enter number of entries:"))
Keys=[int(input('Enter key:')) for i in range(entries)]
print('list of tuples:')
lst=[(Keys,Keys**2) for Keys in Keys]
print(lst)
