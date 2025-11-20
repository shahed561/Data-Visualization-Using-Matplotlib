import matplotlib.pyplot as plt
import numpy as np


subjects = ["Math", "English", "Science", "arabic"]
scores = [82, 74, 91, 97]


days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
temps = [22, 25, 24, 28, 26]

plt.bar(subjects, scores)
plt.xlabel("Subjects")
plt.ylabel("Scores")
plt.title("Scores by Subject")
plt.show()


scores_np = np.array(scores)
plt.hist(scores_np)
plt.title("Distribution of Scores")
plt.show()


plt.plot(days, temps, color='skyblue', marker='o')
plt.title("Daily Temperatures") 
plt.show()
