
# Standard Drawing Package

shapes = []

while True:
    print("\n===== DRAWING PACKAGE =====")
    print("1. Draw")
    print("2. Move")
    print("3. Copy")
    print("4. Delete")
    print("5. Rotate")
    print("6. Display")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        name = input("Enter shape name: ")
        x = int(input("Enter X coordinate: "))
        y = int(input("Enter Y coordinate: "))

        shapes.append({"name": name, "x": x, "y": y, "angle": 0})
        print("Shape drawn successfully!")

    elif choice == '2':
        name = input("Enter shape name to move: ")
        for s in shapes:
            if s["name"] == name:
                s["x"] = int(input("Enter new X: "))
                s["y"] = int(input("Enter new Y: "))
                print("Shape moved successfully!")
                break
        else:
            print("Shape not found!")

    elif choice == '3':
        name = input("Enter shape name to copy: ")
        for s in shapes:
            if s["name"] == name:
                new_shape = s.copy()
                shapes.append(new_shape)
                print("Shape copied successfully!")
                break
        else:
            print("Shape not found!")

    elif choice == '4':
        name = input("Enter shape name to delete: ")
        for s in shapes:
            if s["name"] == name:
                shapes.remove(s)
                print("Shape deleted successfully!")
                break
        else:
            print("Shape not found!")

    elif choice == '5':
        name = input("Enter shape name to rotate: ")
        for s in shapes:
            if s["name"] == name:
                angle = int(input("Enter rotation angle: "))
                s["angle"] = (s["angle"] + angle) % 360
                print("Shape rotated successfully!")
                break
        else:
            print("Shape not found!")

    elif choice == '6':
        print("\nAvailable Shapes:")
        for s in shapes:
            print(s)

    elif choice == '7':
        print("Exiting Drawing Package...")
        break

    else:
        print("Invalid choice!")
