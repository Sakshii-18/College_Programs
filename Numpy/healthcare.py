#col : patient 1, ptient 2, and patient3
#row : three illustrative timings reading of heart rate
import numpy as np
heart_rate = np.array([
    [72,80,85],
    [76,72,84],
    [82,85,90]
])
print(heart_rate.mean(axis=0)) #avg heart rate of every patient

print(heart_rate.max(axis=0)) #highets heart rate of every patient

print(heart_rate>80) #Reading above threshold 80

