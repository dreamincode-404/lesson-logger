import csv
import datetime
from pathlib import Path

#the folder where main.py is saved
project_folder = Path(__file__).resolve().parent

#combine folder path to the file name
file_path = project_folder / "logger.csv"

currentDate = datetime.datetime.now() #current date nd time

#get the infomation to log
ask = input("1. What did you practise/Learn today?: ")
rating = int(input("2. How much did you enjoy it(1 - 5?: "))

# COMMENTS FOR DEPENDING ON RATING
#needs coreecting tomorrow

e = "Amazing stuff huhh xD!" #5
d = " Still, pretty fun day.." #4
c = "It wus done at least." #3
b = "Meh.. gud enough" #2
a = "Hahhh.. wanna sleep?" #1

ratingDict = { 1:a, 2:b, 3:c, 4:d, 5:e } #to check num in dictionary

if rating in ratingDict:
    print(f" ...: so your learned: {ask} and rate it {rating} ... ")
    print(ratingDict[rating])
else:
    print("The heck did u type man... gimme numbers x.x..")

headers = ["Learned", "Date", "Rating",]
rows = [
    [ask, currentDate, rating]
]

with open(file_path, mode='a', newline="", encoding="utf-8") as file:
    writer =csv.writer(file)

    if not headers:
        writer.writerow(headers)          #Check if csv header is not populated
    else:
        print("Finish up...")
    writer.writerows(rows)
