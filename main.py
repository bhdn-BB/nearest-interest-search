
def merge(array, temp, left, mid, right):
    inv_count = 0
    i = left
    j = mid
    k = left
    while i <= mid - 1 and j <= right:
        if array[i] <= array[j]:
            temp[k] = array[i]
            k += 1
            i += 1
        else:
            temp[k] = array[j]
            k += 1
            j += 1
            inv_count += mid - i

    while i <= mid - 1:
        temp[k] = array[i]
        k += 1
        i += 1

    while j <= right:
        temp[k] = array[j]
        k += 1
        j += 1

    for i in range(left, right + 1):
        array[i] = temp[i]

    return inv_count


def merge_sort(array, temp, left, right):
    mid = 0
    inv_count = 0
    if right > left:
        mid = int((right + left) / 2)
        inv_count = merge_sort(array, temp, left, mid)
        inv_count += merge_sort(array, temp, mid + 1, right)
        inv_count += merge(array, temp, left, mid + 1, right)
    return inv_count

def count_inversions(array):
    temp = [0] * len(array)
    return merge_sort(array, temp, 0, len(array) - 1)

def compare_arrays(a: list[int], b: list[int]):
    # return list(map(lambda index: b[index], [a.index(i + 1) for i in range(len(b))]))
    indices = []
    for i in range(len(b)):
        indices.append(a.index(i + 1))
    return [b[index] for index in indices]

def get_inversions_from_file(path: str, target_index: int):
    inversions = []
    try:
        with open(path, "r") as file:
            lines = file.readlines()
            target_ratings = list(map(int, lines[target_index].split()[1:]))
            user_count = int(lines[0].split()[0])
            for user in range(1, user_count + 1):
                if user == target_user:
                    continue
                ratings = list(map(int, lines[user].split()[1:]))
                inversions.append((
                    user, count_inversions(compare_arrays(target_ratings, ratings))
                ))
    except:
        print("Сталась помилка")
    return inversions

if __name__ == "__main__":

    filename = input("Enter file name: ")
    target_user = int(input("Enter X: "))

    inversions = get_inversions_from_file(filename, target_user)
    inversions.sort(key=lambda pair: pair[1])

    output_name = f"{filename[:-4].replace("input", "output")}_{target_user}.txt"

    try:
        with open(output_name, "w") as file:
            file.write(f"{target_user}\n")
            for pair in inversions:
                file.write(f"{pair[0]} {pair[1]}\n")
            file.write(f"{target_user}\n")
    except:
        print("Сталась помилка")
