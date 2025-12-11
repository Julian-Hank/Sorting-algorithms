import random as r
import time as t

def cocktail_sort(data):
    start_time = t.time()
    swapped = True
    reduce_iteration = 1
    while swapped:
        swapped = False
        for i in range(len(data) - reduce_iteration):
            if data[i] > data[i+1]:
                data[i], data[i+1] = data[i+1], data[i]
                swapped = True
        for i in range(len(data) - reduce_iteration - 1, reduce_iteration - 1,-1):
            if i > 0 and data[i] < data[i-1]:
                data[i], data[i-1] = data[i-1], data[i]
                swapped = True
        reduce_iteration += 1
    return data, t.time() - start_time
    
if __name__ == "__main__":
    
    data = []

    for i in range(1000):
        data.append(i) 
    r.shuffle(data)
    
    data, time = cocktail_sort(data)
    # time = float(str(time)[:4])
    print(f"{data} \nTime needed: {time} seconds")