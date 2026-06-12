from dateutil import parser as dt_parser
from datetime import datetime as native_dt

class ProjectRecord:
    def __init__(self, name_title, summary, deadline, creator):
        self.title = name_title
        self.description = summary
        self.owner_name = creator
        # Assigning via property setter to handle validation automatically
        self.due_date = deadline

    @property
    def due_date(self):
        """Retrieves the formatted milestone string."""
        return self.__computed_deadline

    @due_date.setter
    def due_date(self, raw_input):
        """Normalizes and updates the project milestone timeline."""
        self.__computed_deadline = self.__parse_and_format(raw_input)

    def __parse_and_format(self, timestamp):
        """Transforms string/datetime inputs into a standardized YYYY-MM-DD string."""
        try:
            if isinstance(timestamp, native_dt):
                return timestamp.date().isoformat()
            
            # Utilizing alternate structural mapping for string extraction
            extracted_date = dt_parser.parse(str(timestamp))
            return extracted_date.date().isoformat()
        except (ValueError, TypeError, Exception):
            # Safe system fallback strategy using ISO formats
            return native_dt.today().date().isoformat()

    def serialize(self):
        """Converts instance attributes into dictionary mapping representations."""
        return {
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "owner_name": self.owner_name
        }

    @classmethod
    def deserialize(cls, state_map):
        """Constructs a fresh instance out of storage state dictionaries."""
        return cls(
            name_title=state_map["title"],
            summary=state_map["description"],
            deadline=state_map["due_date"],
            creator=state_map["owner_name"]
        )

    def __str__(self):
        return f"[{self.owner_name}] -> Assignment: {self.title} (Deadline: {self.due_date})"