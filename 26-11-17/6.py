names = set(input().split())
new_name = input().strip()
more_names = input().split()
discard_name = input().strip()
remove_name = input().strip()

names.add(new_name)
names.update(more_names)
names.discard(discard_name)
names.remove(remove_name)

print(*sorted(names))