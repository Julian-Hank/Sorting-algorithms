import random as r
import time as t
from insertion_sort import insertion_sort

def bucket_sort(data):
    start_time = t.time()
    
    min_wert, max_wert = min(data), max(data)
    wertbereich = max_wert-min_wert

    buckets = []
    bucketareas = []
    for i in range(0,wertbereich,5):
        buckets.append([])
        bucketareas.append((i,i+5))

    print(bucketareas)
    for i in range(len(data)):
        for j in range(len(bucketareas)):
            # print(bucketareas[j][1])
            if bucketareas[j][0] <= data[i] < bucketareas[j][1]:
                buckets[j].append(data[i])

    data = []
    for i in range(len(buckets)):
        bucket_data, x_time = insertion_sort(buckets[i])
        data.extend(bucket_data)

    return data, t.time() - start_time



if __name__ == "__main__":
    data = []

    for i in range(50):
        data.append(i) 
    r.shuffle(data)
    
    data, time = bucket_sort(data)
    # time = float(str(time)[:4])
    print(f"{data} \nTime needed: {time} seconds")
