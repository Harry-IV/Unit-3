from math import *
import random

f = open("data.csv", 'r')
results = open("simulation_results.txt", 'w')

SIMULATIONS = 10000 # number of times we randomly assign the values of the study

data_points = []

f.readline() # skips the header line in the data.csv file

for j in range(15):
    line = f.readline()

    if not line:
        break
    line = line.strip()
    if not line:
        continue  
    values = line.split(",")
    if len(values) < 2:
        continue

    # if comparing lyrical to no music, change line 27 to values[1].
    # if comparing focus to no music, change line 27 to values[2].
    data_points.append(values[0])
    data_points.append(values[1])

count = 0

for i in range(SIMULATIONS):
    random.shuffle(data_points)
    no_music = data_points[0:15]
    lyrical_music = data_points[15:30]
    no_music_sum = 0
    lyrical_music_sum = 0
    for k in range(15):
        no_music_sum += int(no_music[k])
        lyrical_music_sum += int(lyrical_music[k])
    
    no_music_avg = no_music_sum / 15.0
    lyrical_music_avg = lyrical_music_sum / 15.0
    difference = lyrical_music_avg - no_music_avg
    difference = "{:.2f}".format(difference)

    """Value on the right in the if statement is the difference between
    two categorical variable averages in an experiment. -19.67 is the
    difference between no music and lyrical music score averages and -14.47
    is the difference between no music and focus music score averages"""

    if float(difference) < -19.67:
        count += 1
    results.write(f'{difference}\n')

print(count / SIMULATIONS)

f.close()
results.close()