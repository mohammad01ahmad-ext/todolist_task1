# To-do List — Task 1 

This project builds a small REST API for managing tasks (to-do items) using FastAPI. 

## Core Requirements: 
A Task resource with these fields: id (auto-generated UUID), title (required, 1–100 chars), description (optional), status (enum: todo, in_progress, done, defaults to todo), priority (enum: low, medium, high), created_at, updated_at.
Implement these endpoints:
 - POST /tasks — create a task
 - GET /tasks — list all tasks, with optional query filters ?status= and ?priority=
 - GET /tasks/{id} — get one task
 - PUT /tasks/{id} — full update
 - PATCH /tasks/{id} — partial update (e.g. just change status)
 - DELETE /tasks/{id} — delete a task

## Folder Structure: 

todolist-task1/
├── main <- entry point of the app
├── app/
│   ├── api/
│   │   └── v1 /
│   │       └── tasks.py  
│   ├── db/
│   │   ├── database.py
│   │   └── models.py
│   ├── schemas/
│   │   └── task.py
│   └── services/
│       └── task_service.py
├── test/
│   ├── conftest.py
│   └── test_tasks.py
└── .env
