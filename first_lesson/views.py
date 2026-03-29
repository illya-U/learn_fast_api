from fastapi import HTTPException

from fastapi import APIRouter

from first_lesson.models import TaskResponse, TaskCreate

tasks: list[dict] = []
counter: int = 0


router = APIRouter(prefix="/tasks", tags=["tasks"])


# GET /tasks?skip=0&limit=10  — query parameters
@router.get("/", response_model=list[TaskResponse])
def get_tasks():
    return tasks


# GET /tasks/{task_id} — получить один таск
# task_id здесь — это path parameter
@router.get("/{task_id}", response_model=TaskResponse)
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task
    raise HTTPException(status_code=404, detail="Task not found")


# POST /tasks — создать таск
@router.post("/", response_model=TaskResponse, status_code=201)
def create_task(task_data: TaskCreate):
    global counter
    task = {"id": counter, **task_data.model_dump()}
    tasks.append(task)
    counter += 1
    return task


# PUT /tasks/{task_id} — обновить таск
@router.put("/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, task_data: TaskCreate):
    for task in tasks:
        if task["id"] == task_id:
            task.update(task_data.model_dump())
            return task
    raise HTTPException(status_code=404, detail="Task not found")


# DELETE /tasks/{task_id} — удалить таск
@router.delete("/{task_id}", status_code=204)
def delete_task(task_id: int):
    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            tasks.pop(i)
            return
    raise HTTPException(status_code=404, detail="Task not found")