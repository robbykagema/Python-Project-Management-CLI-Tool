class ProjectAssignment:
    def __init__(self, uid, parent_project, headline, tracking_state="Pending", assignee=None):
        self.task_id = str(uid)
        self.project_title = parent_project
        self.title = headline
        self.status = tracking_state
        
        # Using a ternary expression with alternative fallback value string
        self.assigned_to = assignee if assignee is not None else "None Assigned"

    def set_as_finished(self):
        """Flips the structural state evaluation to a resolved status."""
        self.status = "Complete"

    def export_data(self):
        """Transforms structural fields into a primitive dictionary model."""
        return {
            "task_id": self.task_id,
            "project_title": self.project_title,
            "title": self.title,
            "status": self.status,
            "assigned_to": self.assigned_to
        }

    @classmethod
    def import_data(cls, source_record):
        """Re-initializes object states from dictionary structures."""
        return cls(
            uid=source_record["task_id"],
            parent_project=source_record["project_title"],
            headline=source_record["title"],
            tracking_state=source_record["status"],
            assignee=source_record["assigned_to"]
        )

    def __str__(self):
        return f"ID-{self.task_id} // Project: '{self.project_title}' -> Action: {self.title} | Status: [{self.status}] (Worker: {self.assigned_to})"