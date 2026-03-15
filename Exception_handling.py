# try:
#     n=10
#     result=n/5
# except ZeroDivisionError:
#     print("cant be divided")

# except ValueError:
#     print("enter a valid number")

# else:
#     print("result is",result)

# finally:
#     print("execution complete")

# try:
#     x=int("str")
#     result=1/x
# except ValueError:
#     print("not valid")
# except ZeroDivisionError:
#     print("zero is not valid")

# a=["10","twenty",30]
# try:
#     total=int(a[0])+int(a[3])
# except (ValueError,TypeError) as e:
#     print("error",e)

# except IndexError:
#     print("index out of range")

# try:
#     result="100"/20
# except ArithmeticError:
#     print("arithmetix error")

# except:
#     print("something went wrong")

# def set(age):
#     if age<0:
#         raise ValueError("age cannot be negative or 0")
#     print(f"age set to {age}")

# try:
#     set(5)
# except ValueError as e:
#     print(e)

class ageError(Exception):
    pass

def set(age):
    if age<0:
        raise ageError("age cannot be negative")
    print(f"age set to {age}")

try:
    set(-5)
except ageError as e:
    print(e)