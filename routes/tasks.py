from datetime import datetime, timezone

from fastapi import APIRouter, Body, HTTPException, Path, status

from schemas.tasks import TaskCreate, TaskResponse, TaskUpdate

router = APIRouter(prefix="/tasks", tags=["Tasks"])

fake_tasks_db: list[dict] = []


@router.post("/", status_code=status.HTTP_201_CREATED, response_model=TaskResponse)
async def create_task(
    task: TaskCreate = Body(
        openapi_examples={
            "task_created": {
                "summary": "Exemplo de tarefa criada com sucesso",
                "description": "Payload enviado para a criação de uma tarefa",
                "value": {
                    "name": "Pagar fatura cartão",
                    "description": "Pagar a fatura do cartão da Nubank",
                    "start_date": "2026-06-07T00:00:00",  # ISO 8601
                    "deadline": "2026-06-10T00:00:00",
                },
            }
        }
    ),
):
    task_data = task.model_dump()
    task_id = len(fake_tasks_db) + 1

    task_record = {
        **task_data,
        "id": task_id,
        "created_at": datetime.now(tz=timezone.utc),
    }

    fake_tasks_db.append(task_record)
    return task_record


@router.get("/", status_code=status.HTTP_200_OK, response_model=list[TaskResponse])
async def get_all_tasks():
    return fake_tasks_db


@router.get("/{task_id}", status_code=status.HTTP_200_OK, response_model=TaskResponse)
async def get_task_by_id(task_id: int = Path(gt=0)):
    task = next((t for t in fake_tasks_db if t["id"] == task_id), None)

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Task not found"
        )

    return task


@router.put("/{task_id}", status_code=status.HTTP_200_OK, response_model=TaskResponse)
async def update_task_by_id(task_update: TaskCreate, task_id: int = Path(gt=0)):

    task = next((t for t in fake_tasks_db if t["id"] == task_id), None)

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Task not found"
        )

    task_index = fake_tasks_db.index(task)

    updated_task = {
        **task_update.model_dump(),
        "id": task["id"],
        "created_at": task["created_at"],
    }

    fake_tasks_db[task_index] = updated_task
    return updated_task


@router.patch("/{task_id}", status_code=status.HTTP_200_OK, response_model=TaskResponse)
async def update_task_partially_by_id(
    task_update: TaskUpdate, task_id: int = Path(gt=0)
):
    task = next((t for t in fake_tasks_db if t["id"] == task_id), None)

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Task not found"
        )

    task_index = fake_tasks_db.index(task)

    update_data = task_update.model_dump(exclude_unset=True)
    task.update(update_data)

    fake_tasks_db[task_index] = task
    return task
