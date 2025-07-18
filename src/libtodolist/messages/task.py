from libtodolist.messages.category import Category
from libtodolist.messages.common import ResponseBaseModel
from libtodolist.messages.category import Category
from libtodolist.messages.status import Status
from libutil.util import BaseModel
from typing import List


class Task(BaseModel):
    code: str
    title: str
    description: str
    priority: int
    category: Category
    status: Status


class GetTaskResponse(ResponseBaseModel):
    data: list[Task]
