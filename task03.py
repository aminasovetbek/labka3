s = input().strip()

word_to_digit = {
    "ZER": "0", "ONE": "1", "TWO": "2", "THR": "3", "FOU": "4",
    "FIV": "5", "SIX": "6", "SEV": "7", "EIG": "8", "NIN": "9"
}

digit_to_word = {v: k for k, v in word_to_digit.items()}

for op in "+-*":
    if op in s:
        left, right = s.split(op)
        operator = op
        break

def to_number(st):
    res = ""
    for i in range(0, len(st), 3):
        res += word_to_digit[st[i:i+3]]
    return int(res)

a = to_number(left)
b = to_number(right)


if operator == "+":
    result = a + b
elif operator == "-":
    result = a - b
else:
    result = a * b

result_str = str(result)
answer = ""

for d in result_str:
    answer += digit_to_word[d]

print(answer)
