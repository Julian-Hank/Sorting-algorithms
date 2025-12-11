import random as r
import time as t

#my try
# def insertion_sort(data):
#     start_time = t.time()
#     for i in range(1,len(data)):
#         for j in range(i):
#             if data[i-j] < data[i-j-1]:
#                 data[i-j], data[i-j-1] = data[i-j-1], data[i-j]
#     return data, t.time() - start_time

# me + chatgpt
def insertion_sort(data):
    start_time = t.time()
    for i in range(1, len(data)):
        current_val = data[i]
        
        j = i-1 
        
        while data[j] > current_val and j >= 0:
            data[j+1] = data[j] 
            j -= 1
            
        data[j+1] = current_val 
    
    return data, t.time() - start_time



if __name__ == "__main__":
    data = []

    for i in range(100):
        data.append(i) 
    r.shuffle(data)
    
    data, time = insertion_sort(data)
    # time = float(str(time)[:4])
    print(f"{data} \nTime needed: {time} seconds")
