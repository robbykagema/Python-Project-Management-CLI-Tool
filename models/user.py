from models.person import BaseEntity

class AccountUser(BaseEntity):
    def __init__(self, full_name, electronic_mail):
        # Call the renamed parent class constructor to pass up common properties
        super().__init__(identifier_name=full_name)
        self.email = electronic_mail

    def save_state(self):
        """Compiles the instance parameters into a serializable dictionary data format."""
        return {
            "name": self.name, 
            "email": self.email
        }

    @classmethod
    def load_state(cls, dictionary_source):
        """Constructs an active object instance out of dictionary records."""
        return cls(
            full_name=dictionary_source["name"], 
            electronic_mail=dictionary_source["email"]
        )

    def __str__(self):
        return f"Member: {self.name} | Contact: {self.email}"