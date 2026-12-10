names = set(input().split())
n = int(input())
for _ in range(n):
    cmd, name = input().split()
    if cmd == "ADD":
        names.add(name)
    elif cmd == "DISCARD":
        names.discard(name)
    elif cmd == "REMOVE":
        names.remove(name)
    elif cmd == "HAS":
        print(name in names)
print(sorted(names))