def count_vowels(input_string):
    vowels="aeiouAEIOU"
    count = 0
    for ch in input_string:
        if ch in vowels:
            count+=1
    return count

input_string=input()
vowel_count=count_vowels(input_string)
print(vowel_count)



