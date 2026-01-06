def is_palindrome(string, left = 0, right = None):
    if right is None:
        right = len(string) - 1
        
    if left >= right:
        return True
    
    if string[left].lower() != string[right].lower():
        return False
        
    return is_palindrome(string, left + 1, right - 1)

string = input()
is_true = is_palindrome(string)
print(is_true)