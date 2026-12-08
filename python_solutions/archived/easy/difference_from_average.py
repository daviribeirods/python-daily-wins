# URL: https://www.codewars.com/kata/568ff914fc7a40a18500005c/train/python

def distances_from_average(test_list: list) -> list:
    mean = sum(test_list) / len(test_list)
    return [round(mean-i, 2) for i in test_list]

values = distances_from_average([55,95,62,36,48])
print(values)