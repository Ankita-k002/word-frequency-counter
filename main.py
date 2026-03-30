"""
this a small fun code to check how many words occur, how many times in the whole lyrics
"""

lyrics = input("Enter lyrics: ") # copy and paste a song lyrics you want

words = lyrics.split()   # converts string into list of words

word_count = {}  # empty dictionary to store the key words and their occurrence

for word in words:
    if word in word_count:
        word_count[word] += 1  # +1 to the count of a previously occurred word
    else:
        word_count[word] = 1  # count of new word as 1

print(word_count)
