
# Vacuum Cleaner Agent

rooms = {}

n = int(input("Enter number of rooms: "))

# Get room status from user
for i in range(n):
    room = input("Enter room name: ")
    status = input("Enter status (Dirty/Clean): ").capitalize()

    rooms[room] = status

# Get starting location
location = input("Enter starting room: ")

if location not in rooms:
    print("Invalid starting room!")

elif any(status not in ["Dirty", "Clean"]
         for status in rooms.values()):
    print("Invalid room status!")

else:
    print("\nInitial Room Status:", rooms)

    # Vacuum cleaner agent
    for room in rooms:

        location = room
        print("\nVacuum is in room:", location)

        if rooms[location] == "Dirty":
            print("Room is Dirty. Cleaning...")
            rooms[location] = "Clean"
        else:
            print("Room is already Clean.")

        print("Current Status:", rooms)

    print("\nAll rooms cleaned successfully!")
    print("Final Room Status:", rooms)
