# Nama: Muhammad Ahdan
# Nim: D0425317
# Kelas: B Sistem Informasi

def binary_search(arr, x):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == x:
            return mid
        elif arr[mid] < x:
            low = mid + 1
        else:
            high = mid - 1

    return -1

arr = [50, 60, 70, 80, 90]
print("Binary Search:", binary_search(arr, 70))