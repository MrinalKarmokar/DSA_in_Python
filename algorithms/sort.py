arr = [5,4,3,2,1]

def bubble_sort(arr):
    for i in range(len(arr)-1):
        inversion = 0
        for j in range(len(arr)-i-1):
            if arr[j] > arr[j+1]:
                inversion = 1
                arr[j], arr[j+1] = arr[j+1], arr[j]
        if inversion == 0:
            break
    print(arr)

def selection_sort(arr):
    for i in range(len(arr)):
        min_idx = i
        for j in range(i+1, len(arr)):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    print(arr)

# def insertion_sort(arr):
#     for i in range(1,len(arr)):
#         key = arr[i]
#         j = i - 1
#         while j>0 and arr[j]>key:
#             arr[j+1] = arr[j]
#             j -= 1
#         arr[j+1] = key
#     print(arr)

        

# bubble_sort(arr)
# selection_sort(arr)
# insertion_sort(arr)