from read_input import read_file

def day_1(input: list[str]):
    counter_dict = {k:0 for k in input}
    for k in counter_dict.keys():
        counter_dict[k] = input.count(k)

    sorted_dict = sorted(counter_dict.items(), key=lambda item: item[1])

    # PART 1
    most_common_items = [i for i in sorted_dict[::-1][:3]]
    most_common_keys = [int(k[0]) for k in most_common_items]

    total = 1
    for num in most_common_keys:
        total*=num
    print(total)

    # PART 2
    least_common_items = [i for i in sorted_dict[:3]]
    least_common_keys = [int(k[0]) for k in least_common_items]

    total = 1
    for num in least_common_keys:
        total*=num
    print(total)


if __name__ == "__main__":
    day = 1
    day_1(read_file(day))