def get_index(numbers, target, index = 0):
    if not numbers:
        return -1
    
    if numbers[0] == target:
        return index
        
    return get_index(numbers[1:], target, index + 1)

input_number = input().split()
numbers = list(map(int, input_number))
target = int(input())


number_index = get_index(numbers, target)
print(number_index) 