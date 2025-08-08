from typing import List

from libtodolist.messages.common import ResponseBaseModel
from libutil.util import BaseModel
from .category import Category
from .status import Status


class CategoryForTask(BaseModel):
    code: str
    label: str


class TaskForTasks(BaseModel):
    title: str
    status_code: str
    category_code: str
    code: str


class StatusForTasks(BaseModel):
    code: str
    label: str


class Tasks(BaseModel):
    tasks: List[TaskForTasks]
    categories: List[CategoryForTask]
    statuses: List[StatusForTasks]


class Task(BaseModel):
    code: str
    title: str
    description: str
    priority: int
    category: Category
    status: Status


class GetTasksResponse(ResponseBaseModel):
    data: Tasks


class GetTaskResponse(ResponseBaseModel):
    data: Task


def tasks_format(raw_rows):

    the_tasks = []
    the_categories = []
    the_statuses = []
    the_task = Tasks(tasks=the_tasks, categories=the_categories, statuses=the_statuses)
    for row in raw_rows:
        the_task.tasks.append(
            TaskForTasks(
                code=row["code"], title=row["title"], status_code=row["status_code"], category_code=row["category_code"]
            )
        )
        the_task.categories.append(CategoryForTask(code=row["category_code"], label=row["category_label"]))
        the_task.statuses.append(StatusForTasks(code=row["status_code"], label=row["status_label"]))
    return the_task


def task_format(row):
    tasks = Task(
        code=row["code"],
        title=row["title"],
        description=row["description"],
        priority=row["priority"],
        category=Category(code=row["category_code"], label=row["category_label"]),
        status=Status(code=row["status_code"], label=row["status_label"]),
    )
    return tasks
