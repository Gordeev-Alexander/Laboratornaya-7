def mostFreqChar(s):

    if not s:
        return ['', 0]

    freq = {}
    for char in s:
        if char in freq:
            freq[char] += 1
        else:
            freq[char] = 1

    max_char = s[0]
    max_count = freq[max_char]

    for char, count in freq.items():
        if count > max_count:
            max_count = count
            max_char = char

    return [max_char, max_count]

def main():
    s = input()
    result = mostFreqChar(s)
    print(result)

if __name__ == "__main__":
    main()