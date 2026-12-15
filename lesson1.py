nums = [1, 2, 3, 4]

def process_numbers(numbers): 
    total = 0
    for n in numbers:
        if n % 2 == 0:
            total += double(n)
    return total

def double(x):
    return x * 2

result = process_numbers(nums)
print("Result:", result)

'''
- in line 3, (numbers) is just a placeholder
- in line 4, n is 1 because it's the first element in the list
- n % 2 == 0 basically means is this number even? If odd the answer 
is always 1 (so doesn't == 0), if even always 0 (so does == 0 therefore you continue to next line)
- 

'''