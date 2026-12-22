def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[0]

    left = []
    right = []

    for i in range(1, len(arr)):
        if arr[i] <= pivot:
            left.append(arr[i])
        else:
            right.append(arr[i])

    return quick_sort(left) + [pivot] + quick_sort(right)


user_input = input("Enter numbers separated by spaces: ")
pieces = user_input.split()

arr = []
for item in pieces:
    arr.append(int(item))

print("Original Array:", arr)
print("Sorted Array:", quick_sort(arr))
