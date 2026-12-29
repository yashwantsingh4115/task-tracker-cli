# Task Tracker CLI

A small command line app to keep track of my tasks. It is written in Python and saves everything in a `tasks.json` file in the current directory.

Project idea: https://roadmap.sh/projects/task-tracker

## Requirements

Python 3.6 or above. No external libraries.

## Usage

```bash
python task_cli.py add "Buy groceries"
python task_cli.py update 1 "Buy groceries and cook dinner"
python task_cli.py delete 1

python task_cli.py mark-in-progress 1
python task_cli.py mark-done 1

python task_cli.py list
python task_cli.py list todo
python task_cli.py list in-progress
python task_cli.py list done
```

## Task properties

Each task has an `id`, `description`, `status`, `createdAt` and `updatedAt`.
