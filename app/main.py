import sys
import os
import subprocess
import shlex

BUILTINS = {"exit", "echo", "type", "pwd", "cd"}
def find_executable(cmd):
    path_env = os.environ.get("PATH", "")
    for directory in path_env.split(":"):
        full_path = os.path.join(directory, cmd)
        if os.path.isfile(full_path) and os.access(full_path, os.X_OK):
            return full_path
    return None

def handle_redirection(parts):
    redirect_file = None

    if ">" in tokens:
        i = tokens.index(">")
        redirect_file = tokens[i + 1]
        tokens = tokens[:i]

    elif "1>" in tokens:
        i = tokens.index("1>")
        redirect_file = tokens[i + 1]
        tokens = tokens[:i]

    return tokens, redirect_file


def handle_cd(parts):
    if len(parts) < 2:
        return

    raw_path = parts[1]
    path = os.path.expanduser(raw_path)

    if not os.path.isabs(path):
        path = os.path.abspath(path)

    if os.path.isdir(path):
        os.chdir(path)
    else:
        print(f"cd: {path}: No such file or directory")

def main():
    while True:
        sys.stdout.write("$ ")
        sys.stdout.flush()

        command = input().strip()
        if not command:
            continue

        args = shlex.split(command)

        redirect_file = None
        if ">" in args:
            i = args.index(">")
            redirect_file = args[i + 1]
            args = args[:i]
        elif "1>" in args:
            i = args.index("1>")
            redirect_file = args[i + 1]
            args = args[:i]

        cmd = args[0]
        parts = args

        if cmd == "exit":
            break

        elif cmd == "echo":
            print(" ".join(parts[1:]))

        elif cmd == "pwd":
            print(f"{os.getcwd()}")

        elif cmd == "cd":
            handle_cd(parts)

        elif cmd == "type":
            if len(parts) < 2:
                continue

            target = parts[1]

            if target in BUILTINS:
                print(f"{target} is a shell builtin")
            else:
                executable = find_executable(target)
                if executable:
                    print(f"{target} is {executable}")
                else:
                    print(f"{target}: not found")

        else:
            executable = find_executable(cmd)
            if executable:
                subprocess.run([cmd] + parts[1:], executable=executable)
            else:
                print(f"{cmd}: command not found")


if __name__ == "__main__":
    main()
