import os
import re
import shutil

os.chdir('module/root_folder')


def format_size(size: int) -> str:
    if size < 1024:
        return f"{size}B"
    elif size < 1024 ** 2:
        return f"{size // 1024}KB"
    elif size < 1024 ** 3:
        return f"{size // 1024 ** 2}MB"
    else:
        return f"{size // 1024 ** 3}GB"


def remove_file_directory(path_with_file_name):
    path_with_file_name = path_with_file_name.replace('rm ', '')

    if os.path.isfile(path_with_file_name):
        os.remove(path_with_file_name)
    elif os.path.isdir(path_with_file_name):
        if not os.listdir(path_with_file_name):
            os.rmdir(path_with_file_name)
        else:
            shutil.rmtree(path_with_file_name)
    elif '.' in path_with_file_name.strip()[-4:]:
        found = False
        for filename in os.listdir(os.getcwd()):
            if filename.endswith(path_with_file_name.strip()[-4:]):
                filepath = os.path.join(os.getcwd(), filename)
                if os.path.isfile(filepath):
                    os.remove(filepath)
                    found = True
        if not found:
            print(f"File extension {path_with_file_name.strip()[-4:]} not found in this directory")
    else:
        try:
            os.remove(path_with_file_name)
        except FileNotFoundError:
            print("No such file or directory")


def rename_or_move_a_file(old_name: str, new_name: str):
    # ---------- move by extension ----------
    if old_name.startswith("."):
        files = [
            filename for filename in os.listdir()
            if os.path.isfile(filename) and filename.endswith(old_name)
        ]

        # Check for matching files first
        if not files:
            print(f"File extension {old_name} not found in this directory")
            return

        # Only now check the destination
        if not os.path.isdir(new_name):
            print("No such file or directory")
            return

        for filename in files:
            src = filename
            dst = os.path.join(new_name, filename)

            if os.path.exists(dst):
                while True:
                    print(f"{filename} already exists in this directory. Replace? (y/n)")
                    answer = input()

                    if answer == "y":
                        os.remove(dst)
                        shutil.move(src, dst)
                        break
                    elif answer == "n":
                        break
                continue

            shutil.move(src, dst)

        return

    # ---------- existing mv functionality ----------
    if not os.path.exists(old_name):
        print("No such file or directory")
        return

    if os.path.isdir(new_name):
        dst = os.path.join(new_name, os.path.basename(old_name))

        if os.path.exists(dst):
            while True:
                print(f"{os.path.basename(old_name)} already exists in this directory. Replace? (y/n)")
                answer = input()

                if answer == "y":
                    os.remove(dst)
                    shutil.move(old_name, dst)
                    break
                elif answer == "n":
                    break
            return

        shutil.move(old_name, dst)
        return

    if os.path.exists(new_name):
        print("The file or directory already exists")
        return

    shutil.move(old_name, new_name)


def make_directory(directory_name):
    try:
        os.mkdir(directory_name)
    except FileExistsError:
        print("The directory already exists")


def copy_a_file_and_save_in_a_new_directory(src: str, dst: str):
    # ---------- copy by extension ----------
    if src.startswith("."):
        if not os.path.isdir(dst):
            print("No such file or directory")
            return

        found = False

        for filename in os.listdir():
            if filename.endswith(src):
                found = True

                source = filename
                destination = os.path.join(dst, filename)

                if os.path.exists(destination):
                    while True:
                        print(f"{filename} already exists in this directory. Replace? (y/n)")
                        answer = input()

                        if answer == "y":
                            shutil.copy2(source, destination)
                            break
                        elif answer == "n":
                            break
                    continue

                shutil.copy2(source, destination)

        if not found:
            print(f"File extension {src} not found in this directory")

        return

    # ---------- normal copy ----------
    if not os.path.isfile(src):
        print("No such file or directory")
        return

    if os.path.isdir(dst):
        destination = os.path.join(dst, os.path.basename(src))

        if os.path.exists(destination):
            print(f"{os.path.basename(src)} already exists in this directory")
            return

        shutil.copy2(src, destination)
        return

    if os.path.exists(dst):
        print("The file or directory already exists")
        return

    shutil.copy2(src, dst)


pattern = re.compile(
    r"^cd ([A-Za-z]:(?:\\[^\\]+)+|[^\\]+(?:\\[^\\]+)*)$"
)

print("Input the command")

while True:
    input_command = input()

    if input_command == "pwd":
        print(os.getcwd())

    elif input_command == "ls":
        if len(os.listdir('.')) > 0:
            dirs_even = [print(item) for item in os.listdir('.') if '.' not in item]
            files_odd = [print(item) for item in os.listdir('.') if '.' in item]
    elif input_command == "ls -l":
        if len(os.listdir('.')) > 0:
            dirs_even = [print(item) for item in os.listdir('.') if '.' not in item]
            files_odd = [print(item, os.stat(item).st_size) for item in os.listdir('.') if '.' in item]
    elif input_command == "ls -lh":
        if len(os.listdir('.')) > 0:
            dirs_even = [print(item) for item in os.listdir('.') if '.' not in item]
            files_odd = [print(item, format_size(os.stat(item).st_size)) for item in os.listdir('.') if '.' in item]

    elif input_command == "quit":
        break

    elif "rm" in input_command:
        while input_command == 'rm':
            print("Specify the file or directory")
            input_command = input()
        remove_file_directory(input_command)

    elif "mv" in input_command:
        input_command = input_command.split()
        while len(input_command) < 3 or (input_command[1] == input_command[2]):
            if len(input_command) < 3:
                print("Specify the current name of the file or directory and the new location and/or name")
            elif input_command[1] == input_command[2]:
                print("The file or directory already exists")
            input_command = input().split()

        rename_or_move_a_file(input_command[1], input_command[2])

    elif "cp" in input_command:
        input_command = input_command.split()
        while len(input_command) < 3 or (input_command[1] == input_command[2]) or len(input_command) > 3:
            if len(input_command) < 3:
                print("Specify the file")
            elif len(input_command) > 3:
                print("Specify the current name of the file or directory and the new location and/or name")
            input_command = input().split()

        copy_a_file_and_save_in_a_new_directory(input_command[1], input_command[2])

    elif "mkdir" in input_command:
        input_command = input_command.replace("mkdir", "").split()
        while len(input_command) < 1:
            if len(input_command) < 1:
                print("Specify the name of the directory to be made")
            input_command = input().replace("mkdir", "").split()
        make_directory(input_command[0])

    elif input_command == "cd ..":
        os.chdir(os.path.dirname(os.getcwd()))
        print(os.getcwd())
    elif input_command == "cd":
        print("Invalid command")
    else:
        match = pattern.match(input_command)
        if match:
            path = match.group(1)
            try:
                os.chdir(path)
                print(os.getcwd())
            except FileNotFoundError:
                print("Directory not found")
            except NotADirectoryError:
                print("Not a directory")
        else:
            print("Invalid command")
