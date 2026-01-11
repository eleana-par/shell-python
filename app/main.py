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
        elif command[:4] == "type" and (command[5:] == "echo" or command[5:] == "exit" or command[5:] == "type"):
            print(f"{command[5:]} is a shell builtin")
        elif command[:4] == "type":
            print(f"{command[5:]}: not found")
        else:
            print(f"{command}: command not found")
        sys.stdout.write("$ ")


if __name__ == "__main__":
    main()
