"""
Day 60: Decision Trees
100 Days of Machine Learning - original practice code by Pururaj Chauhan.
Reference fork: https://github.com/Pururajchauhan/100-days-of-machine-learning
(original course material belongs to its original author; this code is my own)
"""

import numpy as np

# One decision-tree split chosen by Gini impurity, computed by hand.
labels = np.array([0, 0, 1, 1, 1, 0, 1, 1, 0, 1, 1, 1])
feature = np.array([2, 3, 5, 6, 7, 3, 8, 9, 4, 7, 8, 10])  # study hours

def gini(y):
    if len(y) == 0: return 0.0
    p = y.mean()
    return 1 - p ** 2 - (1 - p) ** 2

best = None
for t in sorted(set(feature)):
    left, right = labels[feature <= t], labels[feature > t]
    weighted = (len(left) * gini(left) + len(right) * gini(right)) / len(labels)
    if best is None or weighted < best[1]:
        best = (t, weighted)

print("Topic: Decision Trees")
print("Parent Gini impurity:", round(gini(labels), 3))
print(f"Best split: hours <= {best[0]} gives weighted Gini {best[1]:.3f}")
print("Left group labels :", labels[feature <= best[0]])
print("Right group labels:", labels[feature > best[0]])
