import os
import shutil


def security_path(source, destination):
    home = os.environ['HOME']
    root_path = os.path.abspath(os.path.curdir)
    if not os.path.exists(source):
        raise ValueError("source path doesn't exists")
    if home not in root_path:
        raise Exception("the working path should be inside home")
    if root_path not in source or root_path not in destination:
        err = "source and destination path must be inside the working "
        err += "directory"
        raise ValueError(err)


def copy_content(source, destination, security_check=True):
    source_path = os.path.abspath(source)
    destination_path = os.path.abspath(destination)
    if security_check:
        security_path(source_path, destination_path)
    if os.path.exists(destination_path):
        shutil.rmtree(destination_path)
    if os.path.isfile(source_path):
        shutil.copy(source_path, destination_path)
        return
    os.mkdir(destination_path)
    dir_content = os.listdir(source_path)
    dest_paths = {
        os.path.join(source_path, name): os.path.join(destination_path, name)
        for name in dir_content
    }
    for path in dest_paths:
        copy_content(path, dest_paths[path], False)
