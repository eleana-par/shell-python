import sys


def main():
    # TODO: Uncomment the code below to pass the first stage
    sys.stdout.write("$ ")
    pass

    while True:
        command = input()
        if command == "exit":
            break
        elif command[:4] == "echo":
            print(f"{command[5:]}")
        else:
            print(f"{command}: command not found")
        sys.stdout.write("$ ")


if __name__ == "__main__":
    main()
