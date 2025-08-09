from datetime import datetime
from typing import Optional

from pydantic import field_validator

from libtodolist.data import entities
from libtodolist.exceptions import ForbiddenActionException, TaskValidationException, StatusValidationException
from libtodolist.messages import category, status
from libutil.util import BaseModel


class GetTasks(BaseModel):

    def execute(self, ctx, session):
        tasks = entities.task.get_all_user_tasks(session.conn, ctx.id_user)
        return tasks


class GetTaskByCode(BaseModel):
    code: str

    def execute(self, ctx, session):
        task = entities.task.get_user_specific_task(session.conn, ctx.id_user, self.code)
        return task


class AddTask(BaseModel):
    title: str
    description: Optional[str] = None
    priority: Optional[int] = None
    category_code: str
    status_code: str

    @field_validator('title')
    def validate_title(cls, value: str) -> str:
        if not value.isalnum():
            raise ValueError('title must be alphanumeric')
        return value

    def execute(self, ctx, session):
        code = self.generate_task_code()
        status = entities.status.get_by_code(session.conn, self.status_code)
        if not status:
            raise StatusValidationException(f"Status {self.status_code} does not exist!")
        category = entities.category.get_by_code(session.conn, self.category_code)
        if not category:
            raise StatusValidationException(f"Category{self.category_code} does not exist!")

        id_category = entities.category.get_id_by_code(session.conn, self.category_code)
        id_staus = entities.status.get_id_by_code(session.conn, self.status_code)
        entities.task.insert_task(
            session.conn, ctx.id_user, code, self.title, self.description, self.priority, id_category, id_staus
        )

    def generate_task_code(self):
        return f"T{int(datetime.now().timestamp() * 1000)}"


class UpdateTask(BaseModel):

    class Task(BaseModel):
        title: Optional[str] = None
        description: Optional[str] = None
        priority: Optional[int] = None
        category: category.Category
        status: status.Status

    code: str
    task: Task

    def execute(self, ctx, session):
        id_category = entities.category.get_id_by_code(session.conn, self.task.category.code)
        id_status = entities.status.get_id_by_code(session.conn, self.task.status.code)
        entities.task.update_task(
            session.conn,
            ctx.id_user,
            self.code,
            self.task.title,
            self.task.description,
            self.task.priority,
            id_category,
            id_status,
        )

    def _validate(self, conn, ctx):
        task = entities.task.get_user_specific_task(conn.conn, ctx.id_user, self.code)

        if not task:
            raise TaskValidationException(f"Task {self.code} does not exist!")

        if task['id_user'] != ctx.id_user:
            raise ForbiddenActionException()


class DeleteTask(BaseModel):
    code: str

    def execute(self, ctx, session):
        entities.task.delete_task_by_code(session.conn, ctx.id_user, self.code)

    def _validate(self, conn, ctx):
        task = entities.task.get_user_specific_task(conn.conn, ctx.id_user, self.code)

        if not task:
            raise TaskValidationException(f"Task {self.code} does not exist!")
        if task['id_user'] != ctx.id_user:
            raise ForbiddenActionException()
