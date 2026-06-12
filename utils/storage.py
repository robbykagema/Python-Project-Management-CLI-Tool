import os
import json
from models.user import AccountUser
from models.project import ProjectRecord
from models.task import ProjectAssignment

# Realignment targeting our newly structured data file name
FILE_STORE_PATH = os.path.join(os.path.dirname(__file__), "../data/storage.json")

def fetch_stored_records():
    """Extracts raw JSON structural configurations and unmarshals them into runtime objects."""
    if not os.path.exists(FILE_STORE_PATH):
        return {"users": {}, "projects": {}, "tasks": {}}
    
    try:
        with open(FILE_STORE_PATH, "r", encoding="utf-8") as stream:
            payload = json.load(stream)
    except (json.JSONDecodeError, IOError, KeyError):
        # Clean recovery strategy initialization if processing encounters bad states
        return {"users": {}, "projects": {}, "tasks": {}}

    # Rebuilding object maps utilizing our updated class construction methods
    user_registry = {}
    for key_id, info in payload.get("users", {}).items():
        user_registry[key_id] = AccountUser.load_state(info)

    project_registry = {}
    for key_id, info in payload.get("projects", {}).items():
        project_registry[key_id] = ProjectRecord.deserialize(info)

    task_registry = {}
    for key_id, info in payload.get("tasks", {}).items():
        task_registry[key_id] = ProjectAssignment.import_data(info)
    
    return {
        "users": user_registry, 
        "projects": project_registry, 
        "tasks": task_registry
    }

def commit_runtime_records(current_state):
    """Packages all active processing instances into serializable storage schemas."""
    try:
        flat_records = {
            "users": {},
            "projects": {},
            "tasks": {}
        }
        
        # Mapping out assignments using our renamed model exporters
        for k, instance in current_state.get("users", {}).items():
            flat_records["users"][k] = instance.save_state()
            
        for k, instance in current_state.get("projects", {}).items():
            flat_records["projects"][k] = instance.serialize()
            
        for k, instance in current_state.get("tasks", {}).items():
            flat_records["tasks"][k] = instance.export_data()

        with open(FILE_STORE_PATH, "w", encoding="utf-8") as stream:
            json.dump(flat_records, stream, indent=4)
            
    except (IOError, TypeError, ValueError) as system_error:
        print(f"Exception raised while writing serialization map to storage context: {system_error}")