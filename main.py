import random


def generate_data(size):
    nums = []
    for i in range(size):
        nums.append(random.randint(1, 100))
    return nums


def bubble_sort(data):
    nums = data.copy()
    checks = 0
    swaps = 0
    for i in range(len(nums) - 1):
        swapped = False
        for j in range(len(nums) - 1 - i):
            checks += 1
            if nums[j] > nums[j + 1]:
                nums[j], nums[j + 1] = nums[j + 1], nums[j]
                swaps += 1
                swapped = True
        if not swapped:
            break
    return nums, checks, swaps


def selection_sort(data):
    nums = data.copy()
    checks = 0
    swaps = 0
    for i in range(len(nums) - 1):
        small = i
        for j in range(i + 1, len(nums)):
            checks += 1
            if nums[j] < nums[small]:
                small = j
        if small != i:
            nums[i], nums[small] = nums[small], nums[i]
            swaps += 1
    return nums, checks, swaps


def insertion_sort(data):
    nums = data.copy()
    checks = 0
    shifts = 0
    for i in range(1, len(nums)):
        key = nums[i]
        j = i - 1
        while j >= 0:
            checks += 1
            if nums[j] > key:
                nums[j + 1] = nums[j]
                shifts += 1
                j -= 1
            else:
                break
        nums[j + 1] = key
    return nums, checks, shifts


def compare_algorithms(data):
    return {
        "Bubble": bubble_sort(data),
        "Selection": selection_sort(data),
        "Insertion": insertion_sort(data),
    }


def display_results(results):
    for name in results:
        nums, checks, moves = results[name]
        print(name, "- Checks:", checks, "Swaps/Shifts:", moves)


data = generate_data(10)
print("List:", data)

choice = input("1=Bubble, 2=Selection, 3=Insertion: ")
results = compare_algorithms(data)

if choice == "1":
    print("Sorted:", results["Bubble"][0])
elif choice == "2":
    print("Sorted:", results["Selection"][0])
elif choice == "3":
    print("Sorted:", results["Insertion"][0])

tests = {
    "Random": data,
    "Sorted": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Reverse": [10, 9, 8, 7, 6, 5, 4, 3, 2, 1],
    "Nearly Sorted": [1, 2, 4, 3, 5, 6, 7, 9, 8, 10],
}

for name in tests:
    print("\n" + name)
    display_results(compare_algorithms(tests[name]))
