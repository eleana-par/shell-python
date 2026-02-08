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

def handle_redirection(args):
    redirect_file = None

    if ">" in args:
        i = args.index(">")
        redirect_file = args[i + 1]
        args = args[:i]

    elif "1>" in args:
        i = args.index("1>")
        redirect_file = args[i + 1]
        args = args[:i]

    return args, redirect_file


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

        args, redirect_file = handle_redirection(args)

        if not args:
            continue

        cmd = args[0]
        parts = args

        stdout_target = None
        if redirect_file:
            stdout_target = open(redirect_file, "w")
        try:
            # -------- BUILTINS --------
            if cmd == "exit":
                break


            elif cmd == "echo":
                output = " ".join(parts[1:])
                if stdout_target:
                    print(output, file=stdout_target)
                else:
                    print(output)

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

            # -------- EXTERNAL COMMANDS --------
            else:
                executable = find_executable(cmd)
                if executable:
                    subprocess.run(parts, stdout=stdout_target)
                else:
                    print(f"{cmd}: command not found")

        finally:
            if stdout_target:
                stdout_target.close()


if __name__ == "__main__":
    main()
