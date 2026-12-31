rooms = {'A': 'Dirty', 'B': 'Dirty'}
pos = 'A'

while 'Dirty' in rooms.values():
    if rooms[pos] == 'Dirty':
        rooms[pos] = 'Clean'
        print("Cleaned", pos)
    else:
        pos = 'B' if pos == 'A' else 'A'
        print("Moving to", pos)

print("All rooms cleaned:", rooms)
