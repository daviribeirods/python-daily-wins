def count_sheeps(sheep: list) -> int:
    return sum(1 for i in sheep if i == True)


list_sheeps = [True,  True,  True,  False,
  True,  True,  True,  True ,
  True,  False, True,  False,
  True,  False, False, True ,
  True,  True,  True,  True ,
  False, False, True,  True]

print(count_sheeps(list_sheeps))