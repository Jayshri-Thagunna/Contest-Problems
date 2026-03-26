#Chef calls a string snaky if it either starts or ends with the letter 's'.
#You are given a string A of length 4, consisting of only lowercase English letters.
#Is the string A snaky?

a = input().strip() #strip()- removes any leading or trailing whitespace

if a[0]=='s' or a[-1]=='s': #indexing starts at 0, -1 always refers to the very last character beacuse Negative indexing counts from the end.
    print("Yes")
else:
    print("No")

