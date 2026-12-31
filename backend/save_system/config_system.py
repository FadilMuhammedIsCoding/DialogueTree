from backend.data.parser import Parser
import copy
import json
import os
from backend.save_system.save_system import SaveSystem


class ConfigSystem(SaveSystem):
    __instantiated = False

    def __init__(self):
        super().__init__()

        if ConfigSystem.__instantiated: return
        ConfigSystem.__instantiated = True

        self.config_file_path = "config.json"
        self.data = self.get_file_data()

    def set_file_data(self, data: list[str, dict]):
        key = data[0]
        value = data[1]

        if not os.path.isfile(self.config_file_path) or os.path.getsize(self.config_file_path) == 0:
            with open(self.config_file_path, "w") as file:
                json.dump({}, file)

        with open(self.config_file_path, "r+") as file:
            file_data = json.load(file)
            file_data[key] = value
            self.data = file_data

            file.seek(0)
            json.dump(file_data, file, indent=4)
            file.truncate()

    def get_file_data(self):
        if os.path.isfile(self.config_file_path) is False:
            return None

        try:
            with open(self.config_file_path, "r") as file:
                data = json.load(file)
                self.data = data
                return data
        except json.JSONDecodeError:
            return None

    def get_structure_names(self):
        if self.data is None: return None
        return self.data.keys()

    def get_loaded_file_data_copy(self):
        return copy.deepcopy(self.data)

    def delete_file_data(self):
        with open(self.config_file_path, "w") as file:
            self.data = {}
            json.dump({}, file)
