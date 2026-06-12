#  Multi-User Project Tracker CLI Suite

An enterprise-grade Command-Line Tool built in Python to track structural user allocations, milestones, and task matrices.

##  Installation and Activation Protocol
1. **Initialize Virtual Container Matrix via Pipenv:**

```bash
pipenv install --dev
```

2. **Execute Automated Verification Tests:**

```Bash
pipenv run pytest
```


# Command Execution Examples
## Register a New User:
```Bash
pipenv run python main.py add-user --name "<name>" --email "<your-email>"
```

## Bind a New Project:

```Bash
pipenv run python main.py add-project --title "<blah blah blah>" --user "<blah blah blah>" --due "<year-month-day>"
```

## Inject a Dependent Task:

```Bash
pipenv run python main.py add-task --project "<the added project title>" --title "<what you are doing>" --assignee "<--user>"
```

## Flag a Task as Complete:
***N/b: --id "insert number here"***

```Bash
pipenv run python main.py complete-task --id "###"
```

## View Help Menu
Displays the main help manual, detailing all available subcommands and systemic descriptions.

```Bash
pipenv run python main.py --help
```

## View Projects Assigned to a Specific User
To isolate and display only the projects owned by a specific developer (e.g., "robby"), pass the --user flag:

```Bash
pipenv run python main.py list-projects --user "robby"

```

## View All Projects:

```Bash
pipenv run python main.py list-projects
```