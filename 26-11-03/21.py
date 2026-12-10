s = input()

while True:
    start = s.find('[')
    if start == -1:
        break
    end = s.find(']', start)
    s = s[:start] + s[end + 1:]

print(s)