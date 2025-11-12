
#word Break Problem - Simple Version for VS Code

def wordBreak(s, wordDict):
    dp = [True] + [False] * len(s)
    for i in range(1, len(s) + 1):
        dp[i] = any(dp[j] and s[j:i] in wordDict for j in range(i))
    return dp[-1]


# 👉 Input Section
s = input("Enter the string: ")
n = int(input("Enter number of words in dictionary: "))
wordDict = []

for i in range(n):
    word = input(f"Enter word {i+1}: ")
    wordDict.append(word)

# 👉 Output Section
if wordBreak(s, wordDict):
    print("\n✅ True - The string can be segmented using dictionary words.")
else:
    print("\n❌ False - The string cannot be segmented using dictionary words.")