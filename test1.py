def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


s_in = input("请输入要排序的数字（用逗号分隔）: ")
nums = [int(x) for x in s_in.split(",")]
sorted_nums = bubble_sort(nums)
print("排序后的结果:", sorted_nums)
