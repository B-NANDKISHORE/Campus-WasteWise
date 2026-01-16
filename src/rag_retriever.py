import os

def retrieve_rules():
    base_dir = os.path.dirname(os.path.dirname(__file__))
    file_path = os.path.join(base_dir, "data", "local_waste_rules.txt")

    with open(file_path, "r") as file:
        return file.read()
