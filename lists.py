scores = [20, 30, 40, 50, 60]

def get_highest_score(scores):
    high_score = 0

    for i in range(len(scores)):
        if scores[i] > high_score:
            high_score = scores[i]

    return high_score

def get_average_score(scores):
    sum_scores = 0
    n_scores = len(scores)

    for i in range(n_scores):
        sum_scores += scores[i]

    return sum_scores / n_scores

def get_lowest_score(scores):
    low_score = 100000

    for i in range(len(scores)):
        if scores[i] < low_score:
            low_score = scores[i]

    return low_score

print(f"Lowest score of {scores} is {get_lowest_score(scores)}")
print(f"Highest score of {scores} is {get_highest_score(scores)}")
print(f"Average score of {scores} is {get_average_score(scores)}")

print("\n")

nums = [0, 1, 5, 2, 4, 8, 10, 7, 3]

def filter_evens(numbers):
    evens = []

    for i in range(len(numbers)):
        if numbers[i] % 2 == 0:
            evens.append(numbers[i])

    return evens

print(f"The evens in numbers {nums} are {filter_evens(nums)}")