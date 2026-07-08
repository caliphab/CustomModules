import json


class FileHandler:
    """
    FileHandler

    A reusable utility class for storing and retrieving Python objects
    from a JSON file.

    The class automatically converts JSON dictionaries into Python
    objects using the model's `fromDict()` method and converts Python
    objects back into dictionaries using the `toDict()` method.

    Requirements
    ------------
    The model class passed into FileHandler must implement:

        @classmethod
        fromDict(cls, data)

    and

        def toDict(self)

    Parameters
    ----------
    filePath : str
        Path to the JSON file.

    attributes : list
        Reserved for future use. Can be used to define expected object
        attributes or validation rules.

    model : class
        The class responsible for creating objects from dictionaries.
    """

    def __init__(self, filePath, attributes, model):
        self.fileName = filePath
        self.attributes = attributes
        self.model = model

        # Stores all loaded objects in memory.
        # Format:
        # {
        #     "id1": Object,
        #     "id2": Object,
        #     ...
        # }
        self.content = {}

    def load(self):
        """
        Load all records from the JSON file.

        Every JSON object is converted into an instance of the
        supplied model class.

        Example JSON file
        -----------------
        {
            "001": {
                "name": "John",
                "age": 25
            },
            "002": {
                "name": "Mary",
                "age": 30
            }
        }

        Returns
        -------
        dict

        Success:
        {
            "success": True,
            "data": self.content
        }

        Failure:
        {
            "success": False,
            "error": "<error message>"
        }
        """

        try:
            with open(self.fileName, "r", encoding="utf-8") as f:
                data = json.load(f)

            for key, value in data.items():
                self.content[key] = self.model.fromDict(value)

            return {
                "success": True,
                "data": self.content
            }

        except Exception as error:
            return {
                "success": False,
                "error": str(error)
            }

    def save(self):
        """
        Save every object stored in memory to the JSON file.

        Every object is converted into a dictionary using
        its `toDict()` method before being written.

        Returns
        -------
        dict

        Success:
        {
            "success": True
        }

        Failure:
        {
            "success": False,
            "error": "<error message>"
        }
        """

        try:
            with open(self.fileName, "w", encoding="utf-8") as f:
                data = {
                    key: value.toDict()
                    for key, value in self.content.items()
                }

                json.dump(data, f, indent=2)

            return {
                "success": True
            }

        except Exception as error:
            return {
                "success": False,
                "error": str(error)
            }
