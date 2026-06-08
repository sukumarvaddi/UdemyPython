numbers = (0,1,2,3,4,5,6)
print(numbers, sep="; ")
print(*numbers, sep="; ")
print(0,1,2,3,4,5,6,  sep="; ")

def star_testing(*args):

    if len(args) == 0:
        print("No arguments")
        return
    print(args)
    for arg in args:
        print(arg)


star_testing(0,1,2,3,4,5,6)

print()
star_testing()

nums = [1, 2, 3]
print(*nums)          # same as print(1, 2, 3)

params = {"sep": ", ", "end": "!\n", "flush": True}
print(*nums, **params)