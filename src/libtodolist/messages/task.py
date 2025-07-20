from libtodolist.messages.category import Category
from libtodolist.messages.common import ResponseBaseModel
from libutil.util import BaseModel
from typing import List


class CategoryForTask(BaseModel):
    code: str
    label: str


class TaskForTasks(BaseModel):
    title: str
    status_code: str
    category_code: str


class StatusForTasks(BaseModel):
    code: str
    label: str


class Tasks(BaseModel):
    tasks: List[TaskForTasks]
    categories: List[CategoryForTask]
    statuses: List[StatusForTasks]


class GetTaskResponse(ResponseBaseModel):
    data: Tasks
