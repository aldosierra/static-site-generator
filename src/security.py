import os


def security_path(file_path, should_exist=True):
    home = os.environ['HOME']
    root_path = os.path.abspath(os.path.curdir)
    if should_exist and not os.path.exists(file_path):
        raise ValueError("file path doesn't exists")
    if home not in root_path:
        raise Exception("the working path should be inside home")
    if root_path not in file_path:
        err = "file path must be inside the working "
        err += "directory"
        raise ValueError(err)
