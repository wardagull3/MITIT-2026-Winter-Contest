t = int(input())
answers = []
for _ in range(t):
    s = input()
    digit_sum = sum(int(d) for d in s)
    last_digit = int(s[-1])
    if last_digit % 2 == 0 and digit_sum % 3 == 0:
        answers.append("YES")
    else:
        answers.append("NO")
print("\n".join(answers))