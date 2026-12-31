from abc import ABC, abstractmethod


class SaveSystem(ABC):
    __instance = None
    __instantiated = False

    def __new__(cls, *args, **kwargs):
        if cls.__instance is None: cls.__instance = super().__new__(cls)
        return cls.__instance

    @abstractmethod
    def get_file_data(self):
        pass

    @abstractmethod
    def set_file_data(self, data):
        pass
