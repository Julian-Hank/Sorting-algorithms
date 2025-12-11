import random as r
import time as t


def selection_sort(data):
    start_time = t.time()
    for i in range(len(data)-1):
        smallest_n_val, smallest_n_index = data[i+1], i+1
        for j in range(i, len(data)):
            if data[j] < smallest_n_val:
                smallest_n_val, smallest_n_index = data[j], j
        data[i], data[smallest_n_index] = data[smallest_n_index], data[i]
    return data, t.time() - start_time



if __name__ == "__main__":
    data = []

    for i in range(100):
        data.append(i) 
    r.shuffle(data)
    
    data, time = selection_sort(data)
    # time = float(str(time)[:4])
    print(f"{data} \nTime needed: {time} seconds")
