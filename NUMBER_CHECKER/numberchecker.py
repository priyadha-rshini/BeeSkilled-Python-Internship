
def check_even_odd(num):
    if num % 2 == 0:
        print(num, "is Even")
    else:
        print(num, "is Odd")


def check_prime(num):
    if num <= 1:
        return False

    for i in range(2, num):
        if num % i == 0:
            return False

    return True


number = int(input("Enter a number: "))

check_even_odd(number)

if check_prime(number):
    print(number, "is a Prime Number")
else:
    print(number, "is Not a Prime Number")
