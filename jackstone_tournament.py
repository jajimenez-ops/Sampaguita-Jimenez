scores = []
add = 0

def choice():
    choice = int(input("Enter your choice: "))
    return choice
def display_scores(scores):
    print(f"Scores: {scores}")
def add(scores):
    add2 = int(input("Enter a score to add(0 - 10): "))
    scores.append(add2)
    print(f"New Scores: {scores}")
    if add2 >= 0 and add2 <= 10:
        scores.append(add2)

    elif add2 > 10:
        print(f"Invalid score")
        add2 = int(input("Enter a score to add (This time 0 - 10): "))
        if add2 >= 0 and add2 <= 10:
            scores.append(add2)
        else:
            print(f"You just stupid")
            print(f"Score is supposed to be 0 through 10")
            print(f"Entering 0 ")
            scores.append(0)
            print(f"New Scores: {scores}")
def insert(scores):
    index = int(input("Enter your index: "))
    score = int(input("Enter your score: "))
    scores.insert(index, score)
    print(f"New Scores: {scores}")
def remove(scores):
    remove = int(input("Enter your score to remove: "))
    scores.remove(remove)
    print(f"New Scores: {scores}")
def pop(scores):
    print(f"Removing last score")
    scores.pop()
    print(f"New Scores: {scores}")
def count(scores):
    count = int(input("Enter your count: "))
    occurence = scores.count(count)
    print(f"Number of occurence: {occurence}")
    index1 = scores.index(count)
    print(f"First Index: {index1}")
def statistics(scores):
    print(f"Statistics Record")
    print(f"Scores: {scores}")
    print(f"Number of scores: {len(scores)}")
    print(f"Average Scores: {sum(scores) / len(scores):.2f}")
    print(f"Max Scores: {max(scores)}")
    print(f"Min Scores: {min(scores)}")
def sort(scores):
    sorted = str(input("Ascending [A] or Descending [D]: ")).upper()
    if sorted == "A":
        print(f"Ascending Scores: {scores.sort()}")
    elif sorted == "D":
        print(f"Descending Scores: {scores.sort(reverse=True)}")
def reverse(scores):
    scores = scores.reverse()
    print(f"Reversed Scores: {scores}")
def clear(scores):
    scores = scores.clear()
    print(f"Cleared Scores: {scores}")
def back(scores):
    scores = backup.copy()
    print(f"Back up Scores: {scores}")

for i in range(1,6):
    add = int(input(f"Enter Score {i}:"))
    if add >= 0 and add <= 10:
        scores.append(add)
    else:

        print(f"Not a valid score")
        print(f"Entering 0 ")
        scores.append(0)
backup = scores.copy()
print(f"Original Scores: {scores}")
print("Backup Created")
choice = choice()
while choice != 12:
    choice = choice()
    if choice == 1:
        display_scores(scores)
    elif choice == 2:
        add(scores)
    elif choice == 3:
        insert(scores)
    elif choice == 4:
        remove(scores)
    elif choice == 5:
        pop(scores)
    elif choice == 6:
        count(scores)
    elif choice == 7:
        statistics(scores)
    elif choice == 8:
        sort(scores)
    elif choice == 9:
        reverse(scores)
    elif choice == 10:
        clear(scores)
    elif choice == 11:
        back(scores)
import time
from tqdm import tqdm

# Loop from 0 to 99 with a visual loading bar
for i in tqdm(range(100), desc="Loading"):
    time.sleep(0.05)  # Simulates a task taking time

print("Terminating Program")



