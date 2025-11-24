import time

def timer(x):
    total_seconds = x * 60
    while total_seconds:
        total_mins, secs = divmod(total_seconds, 60)
        hours, mins = divmod(total_mins, 60)
        timer_format = '{:02d}:{:02d}:{:02d}'.format(hours, mins, secs)
        print(timer_format, end='\r')
        time.sleep(1)
        total_seconds -= 1
    print("Timer completed!")

def score(score_list):
    total_time = sum(score_list)
    score_value = total_time / 30
    return score_value

def total_score(all_scores):
    overall_score = sum(all_scores)
    return overall_score


all_scores = []

def response():
    score_list = []
    response_1 = input("Want to set a timer for this task? (yes/no) or (y/n): ")
    if response_1.lower() == "yes" or response_1.lower() == "y":
        timer_1 = int(input("Enter the time you want to set the timer for (in Minutes): "))
        score_list.append(timer_1)
        print(f"Timer set for {timer_1} minutes.")
        timer(timer_1)
    response_2 = input("Want a break after a session of work? (yes/no) or (y/n): ")
    if response_2.lower() == "yes" or response_2.lower() == "y":
        break_1 = int(input("Enter the time you want to set the break for (in Minutes): "))
        print(f"Break set for {break_1} minutes.")
        timer(break_1)
    response_3 = input("Did you complete this task? (yes/no) or (y/n): ")
    if response_3.lower() == "yes" or response_3.lower() == "y":
        print("Great! Moving to the next task.")
        task_score = score(score_list)
        print(f"You got {round(task_score, 3)} points for this task.")
        all_scores.append(task_score)
    else:
        print("Here we go again! Let's try to complete it. Let's add one more session.")
        return response()

    



tasks = {}

while True:
    task_0 = input("The first task: ")
    if task_0 == "" or task_0.lower() == "none" or task_0.lower() == "no":
        print("You have no tasks for today!")
        break
    else:
        tasks["task_0"] = task_0
    task_1 = input("The next task: ")
    if task_1 == "" or task_1.lower() == "none" or task_1.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_1"] = task_1
    task_2 = input("The next task: ")
    if task_2 == "" or task_2.lower() == "none" or task_2.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_2"] = task_2
    task_3 = input("The next task: ")
    if task_3 == "" or task_3.lower() == "none" or task_3.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_3"] = task_3
    task_4 = input("The next task: ")
    if task_4 == "" or task_4.lower() == "none" or task_4.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_4"] = task_4
    task_5 = input("The next task: ")
    if task_5 == "" or task_5.lower() == "none" or task_5.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_5"] = task_5
    task_6 = input("The next task: ")
    if task_6 == "" or task_6.lower() == "none" or task_6.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_6"] = task_6
    task_7 = input("The next task: ")
    if task_7 == "" or task_7.lower() == "none" or task_7.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_7"] = task_7
    task_8 = input("The next task: ")
    if task_8 == "" or task_8.lower() == "none" or task_8.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_8"] = task_8
    task_9 = input("The next task: ")
    if task_9 == "" or task_9.lower() == "none" or task_9.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_9"] = task_9
    task_10 = input("The next task: ")
    if task_10 == "" or task_10.lower() == "none" or task_10.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_10"] = task_10
    task_11 = input("The next task: ")
    if task_11 == "" or task_11.lower() == "none" or task_11.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_11"] = task_11
    task_12 = input("The next task: ")
    if task_12 == "" or task_12.lower() == "none" or task_12.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_12"] = task_12
    task_13 = input("The next task: ")
    if task_13 == "" or task_13.lower() == "none" or task_13.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_13"] = task_13
    task_14 = input("The next task: ")
    if task_14 == "" or task_14.lower() == "none" or task_14.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_14"] = task_14
    task_15 = input("The next task: ")
    if task_15 == "" or task_15.lower() == "none" or task_15.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_15"] = task_15
    task_16 = input("The next task: ")
    if task_16 == "" or task_16.lower() == "none" or task_16.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_16"] = task_16
    task_17 = input("The next task: ")
    if task_17 == "" or task_17.lower() == "none" or task_17.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_17"] = task_17
    task_18 = input("The next task: ")
    if task_18 == "" or task_18.lower() == "none" or task_18.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_18"] = task_18
    task_19 = input("The next task: ")
    if task_19 == "" or task_19.lower() == "none" or task_19.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_19"] = task_19
    task_20 = input("The next task: ")
    if task_20 == "" or task_20.lower() == "none" or task_20.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_20"] = task_20
    task_21 = input("The next task: ")
    if task_21 == "" or task_21.lower() == "none" or task_21.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_21"] = task_21
    task_22 = input("The next task: ")
    if task_22 == "" or task_22.lower() == "none" or task_22.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_22"] = task_22
    task_23 = input("The next task: ")
    if task_23 == "" or task_23.lower() == "none" or task_23.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_23"] = task_23
    task_24 = input("The next task: ")
    if task_24 == "" or task_24.lower() == "none" or task_24.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_24"] = task_24
    task_25 = input("The next task: ")
    if task_25 == "" or task_25.lower() == "none" or task_25.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_25"] = task_25
    task_26 = input("The next task: ")
    if task_26 == "" or task_26.lower() == "none" or task_26.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_26"] = task_26
    task_27 = input("The next task: ")
    if task_27 == "" or task_27.lower() == "none" or task_27.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_27"] = task_27
    task_28 = input("The next task: ")
    if task_28 == "" or task_28.lower() == "none" or task_28.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_28"] = task_28
    task_29 = input("The next task: ")
    if task_29 == "" or task_29.lower() == "none" or task_29.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_29"] = task_29
    task_30 = input("The next task: ")
    if task_30 == "" or task_30.lower() == "none" or task_30.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_30"] = task_30
    task_31 = input("The next task: ")
    if task_31 == "" or task_31.lower() == "none" or task_31.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_31"] = task_31
    task_32 = input("The next task: ")
    if task_32 == "" or task_32.lower() == "none" or task_32.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_32"] = task_32
    task_33 = input("The next task: ")
    if task_33 == "" or task_33.lower() == "none" or task_33.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_33"] = task_33
    task_34 = input("The next task: ")
    if task_34 == "" or task_34.lower() == "none" or task_34.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_34"] = task_34
    task_35 = input("The last task: ")
    if task_35 == "" or task_35.lower() == "none" or task_35.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_35"] = task_35
    task_36 = input("The next task: ")
    if task_36 == "" or task_36.lower() == "none" or task_36.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_36"] = task_36
    task_37 = input("The next task: ")
    if task_37 == "" or task_37.lower() == "none" or task_37.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_37"] = task_37
    task_38 = input("The next task: ")
    if task_38 == "" or task_38.lower() == "none" or task_38.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_38"] = task_38
    task_39 = input("The next task: ")
    if task_39 == "" or task_39.lower() == "none" or task_39.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_39"] = task_39
    task_40 = input("The next task: ")
    if task_40 == "" or task_40.lower() == "none" or task_40.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_40"] = task_40
    task_41 = input("The next task: ")
    if task_41 == "" or task_41.lower() == "none" or task_41.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_41"] = task_41
    task_42 = input("The next task: ")
    if task_42 == "" or task_42.lower() == "none" or task_42.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_42"] = task_42
    task_43 = input("The next task: ")
    if task_43 == "" or task_43.lower() == "none" or task_43.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_43"] = task_43
    task_44 = input("The next task: ")
    if task_44 == "" or task_44.lower() == "none" or task_44.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_44"] = task_44
    task_45 = input("The next task: ")
    if task_45 == "" or task_45.lower() == "none" or task_45.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_45"] = task_45
    task_46 = input("The next task: ")
    if task_46 == "" or task_46.lower() == "none" or task_46.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_46"] = task_46
    task_47 = input("The next task: ")
    if task_47 == "" or task_47.lower() == "none" or task_47.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_47"] = task_47
    task_48 = input("The next task: ")
    if task_48 == "" or task_48.lower() == "none" or task_48.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_48"] = task_48
    task_49 = input("The next task: ")
    if task_49 == "" or task_49.lower() == "none" or task_49.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_49"] = task_49
    task_50 = input("The last task: ")
    if task_50 == "" or task_50.lower() == "none" or task_50.lower() == "no":
        print("You have no more tasks for today!")
        break
    else:
        tasks["task_50"] = task_50
        print("Here are your tasks for today:")


print(f"Total number of tasks for today are: {len(tasks)}")

for k, v in tasks.items():
    print(f"\n{k} : {v}")
    response()

print("All tasks for today are completed!")
total_score_value = total_score(all_scores)
print(f"Your overall productivity score for today is: {round(total_score_value, 3)} points.")
print("Done for today! See you tomorrow!")
