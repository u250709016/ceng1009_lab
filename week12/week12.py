# def combine(list1, list2):
#     combined = list1 + list2
#     print(combined)
# a = [1, 23, 4]
# b = [564, 345, 6, 7]
# combine(a, b)
# def common(list1, list2):
#     for element in list1:
#         if element in list2:
#             print(element)
#
# a = [1,2,3,4,5,6,7,8,9]
# b = [4,5,6]
# print(common(a, b))
#
# def check(list):
#     reserved=[]
#     for i in list:
#         reserved.list.insert(0,i)
#     if list == reserved:
#         print("palindrone")
#     else:
#         print("not palindrone")

# def second(arr):
#     largest = max(arr)
#     second = None
#     for number in arr:
#         if number != largest:
#            if second is None or number > second:
#                second = number
#     return second

# def filter_range(a_list):
#     result = []
#     for item in a_list:
#         if 10 <= item <= 50:
#             result.append(item)
#     return result
#
# a = [5,10,25,50,51,33,8]
# print(filter_range(a))


#
# def interleaveString( s1, s2):
#     result = ""
#     for i in range(len(s1)):
#         result += s1[i] + s2[i]
#     return result
#
# print(interleaveString("CAT", "DOG"))


# def factorial(n):
#     result = 1
#     for i in range(1, n+1):
#         result *= i
#     return result
#
# def isStorng(n):
#     total = 0
#     for digit in str(n):
#         total = total + factorial(int(digit))
#     return total == n


# passed = 0
# failed = 0
# total = 0
# count = 0
#
# score = int(input("enter score: "))
# while score != -1:
#     if score >= 60:
#         passed += 1
#     else:
#         failed += 1
#     total = total + score
#     count = count + 1
#     score = int(input("enter score: "))
#
#
#
# print("passed: " + passed)
# print("failed: " + failed)
# if count == 0:
#     print("no score entered")
# else:
#     print("Avarage", total/count)
