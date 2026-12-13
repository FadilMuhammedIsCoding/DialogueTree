import json


class SaveSystem:
    def __init__(self):
        self.current_file_path = "C:/projects/DialogueTree/test.json"

    def get_file_data(self):
        try:
            file = open(self.current_file_path, 'r')
        except FileNotFoundError:
            return None

        data = json.load(file)

        file.close()
        return data

    def set_file_data(self, dictionary):
        with open(self.current_file_path, 'w') as file:
            json.dump(dictionary, file)

        file.close()
