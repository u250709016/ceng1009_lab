
"""

def divide(a,b):
    try:
        print("Baslıyor")
        result = a/b
        print("Result",result)
    except ZeroDivisionError:
        print("Division by zero")
    print("Program finished")


divide(10, 4)
divide(10, 0)



def readposint():
    while True:
        text = input("Enter a positive integer: ")
        try:
            n = int(text)
            if n > 0:
                return n
            else:
                print("this number is not positive")
        except ValueError:
            print(text, "is not an integer")

number = readposint()
print("your number is", number)




def calculate(text):
    parts = text.split()
    if len(parts) != 3:
        return "wrong expression"
    op = parts[1]
    try:
        a = float(parts[0])
        b = float(parts[2])
        if op == "+":
            result = a + b
        elif op == "-":
            result = a - b
        elif op == "*":
            result = a * b
        elif op == "/":
            result = a / b
            return result
        else:
            return "wrong operator"
    except ValueError:
        return "its not a number"
    except ZeroDivisionError:
        return "division by zero"
    return result

while True:
    text = input("Operation (to quit press q):")
    if text == "q":
        break
    print(calculate(text))



def process(data, index):
    try:
        value = data[index]
        result = 100 / value
    except IndexError:
        print("Index out of range")
    except ZeroDivisionError:
        print("you can't divide by zero")
    else:
        print("result is", result)
    finally:
        print("closing")

nums = [4, 0, 5]
process(nums, 0)
process(nums, 1)
process(nums, 7)

"""
prices = {"elma": 10, "muz": 15, "armut": 20}
cart = {"elma": "3", "muz": "iki", "kiraz": "2", "armut": "1"}
def totalCost(prices, cart):
    total = 0
    for item in cart:
        try:
            quantity = int(cart[item)
            total += quantity * prices[item]
        except ValueError:
            print("Its invalid for item", item)
        except KeyError:
            print("there is no any", item)
    return total

print("total cost is", totalCost(prices, cart))
