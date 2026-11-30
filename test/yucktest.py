import random

mood_list = ["bad", "eh", "oki", "good", "great"]
mood_weights = [-6, -3, 1, 3, 5]
boolvals = [True, False]

def change_mood(bad: bool, liked_index: int) -> str:
    value = mood_list[liked_index - (1 if bad else -1)] if ((liked_index > 0) if bad else (liked_index < (len(mood_list) - 1))) else mood_list[(0 if bad else -1)]
    return value

def change_value(value: int, is_liked: bool, bad: bool, mood_weight: int) -> int:
    min_value = 1
    max_value = 15

    new_min, new_max = (min_value, value - 1) if (is_liked if bad else (not is_liked)) else (value + 1, max_value - (mood_weight if bad else mood_weight * -1))
    return random.randint(new_min, new_max) if new_min < new_max else new_min

for i in range(5):
    print(f"index {i} bad True, original mood {mood_list[i]} result {change_mood(True, i)}")
    print(f"index {i} bad False, original mood {mood_list[i]} result {change_mood(False, i)}")

for value in range(1,31):
    for bad in boolvals:
        for liked in boolvals:
            for weight in mood_weights:
                print(f"value {value} bad {bad}, liked {liked}, mood weight {weight}, result {change_value(value, liked, bad, weight)}")
