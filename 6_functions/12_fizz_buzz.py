
def fizz_buzz(number):
    if number % 3 == 0 and number % 5 == 0:
        return "Fizz Buzz"
    elif number % 3 == 0:
        return "Fizz"
    elif number % 5 == 0:
        return "Buzz"
    else :
        return str(number)

next_number  = 0;
while next_number < 99:
    next_number = next_number + 1
    print(fizz_buzz(next_number))
    next_number = next_number + 1
    correct_answer = fizz_buzz(next_number)
    players_answer = correct_answer
    if players_answer != correct_answer:
        print("You lose, the correct answer was {}".format(correct_answer))
        break
else:
    print("You win")
