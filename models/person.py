"""
Module managing base entity configurations and validation routines.
"""

class BaseEntity:
    def __init__(self, identifier_name):
        # Using a distinct internal name for the encapsulated attribute
        self.__raw_name = None
        self.name = identifier_name  # Triggers the setter directly to validate on startup

    @property
    def name(self):
        """Exposes the internal entity name."""
        return self.__raw_name

    @name.setter
    def name(self, incoming_value):
        """Enforces type integrity and strips structural whitespace."""
        if isinstance(incoming_value, str) and incoming_value.strip():
            self.__raw_name = incoming_value.strip()
        else:
            raise ValueError("Provided identity must be a populated string sequence.")