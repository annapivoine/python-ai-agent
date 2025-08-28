import os

def get_files_info(working_directory, directory="."):
    try:
        wd = os.path.abspath(working_directory)
        target_path = os.path.abspath(os.path.normpath(os.path.join(wd, directory)))

        if os.path.commonpath([wd, target_path]) != wd:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    working_directory = os.path.abspath(working_directory)
    target_path = os.path.join(working_directory, directory)
    if not os.path.commonpath(target_path, working_directory):
        print(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
    elif not os.path.isdir(target_path):
        print(f'Error: "{directory}" is not a directory')
    else:
        