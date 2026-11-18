def remove_duplicates(lst):
    result = []

    for item in lst:
        if item not in result:
            result.append(item)
    return result

def find_max(values):
    largest = values[0]
    for num in values:
        if num>largest:
            largest = num
    return largest


def main():
    print(remove_duplicates([1,2,2,3,1]))
    print(find_max([10,5,8,3]))

if __name__ == "__main__":
    main()
