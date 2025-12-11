import random as r
import time as t


def quick_sort(data):
    start_time = t.time()
    pivot = getPivot(data)
    print(f"Pivot: {pivot}")
    data = partition(data, pivot) 
    return data, t.time() - start_time

def getPivot(data):
    first = data[0]
    last = data[-1]
    middle = data[len(data)//2]
    if (first - middle) * (last - first) >= 0: 
        return first
    elif (middle - first) * (last - middle) >= 0:
        return middle
    else:
        return last

def partition(data, pivot):
    high = len(data)-1
    low = 0
    while not low >= high:
        while data[low] < pivot:
            low += 1
        while data[high] > pivot:
            high -= 1
        if low < high:
            data[high], data[low] = data[low], data[high]
    # left_side = data[0,5]
    return data


if __name__ == "__main__":
    
    data = []

    for i in range(50):
        data.append(i) 
    r.shuffle(data)
    
    # data, time = quick_sort(data)
    # print(f"{data} \nTime needed: {time} seconds") 
    