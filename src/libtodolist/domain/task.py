from datetime import datetime
from typing import Any
from unicodedata import category

from libtodolist.exceptions import TaskValidationException
from libtodolist.messages import category, status

from libutil.util import BaseModel
from libtodolist.data import entities
from libtodolist.exceptions import ForbiddenActionException, TaskValidationException
from libtodolist.messages import task


def task_format(raw_rows):

    the_tasks = []
    the_categories = []
    the_statuses = []
    the_task = task.Tasks(tasks=the_tasks, categories=the_categories, statuses=the_statuses)
    for row in raw_rows:
        the_task.tasks.append(
            task.TaskForTasks(title=row["title"], status_code=row["Status_code"], category_code=row["Category_code"])
        )
        the_task.categories.append(task.CategoryForTask(code=row["code"], label=row["Category_label"]))
        the_task.statuses.append(task.StatusForTasks(code=row["code"], label=row["Status_label"]))
    return the_task


class GetTasks(BaseModel):

    def execute(self, ctx, session):
        raw_rows = entities.task.get_all_user_tasks(session.conn, ctx.id_user)
        print(raw_rows)
        tasks = task_format(raw_rows)
        print(tasks)
        return tasks


class GetTaskByCode(BaseModel):
    code: str

    def execute(self, ctx, session):
        raw_rows = entities.task.get_user_specific_tasks(session.conn, ctx.id_user, self.code)
        tasks = task_format(raw_rows)
        return tasks


class AddTask(BaseModel):
    title: str
    description: str
    priority: int
    category_code: str
    status_code: str

    def execute(self, ctx, session):
        code = self.generate_task_code()
        status = entities.status.get_by_code(session.conn, self.status_code)
        if not status:
            entities.status.insert_status(session.conn, self.status_code, 'label')

        id_category = entities.category.get_id_by_code(session.conn, self.category_code)
        id_staus = entities.status.get_id_by_code(session.conn, self.status_code)
        entities.task.insert_task(
            session.conn, ctx.id_user, code, self.title, self.description, self.priority, id_category, id_staus
        )

    def generate_task_code(self):
        return f"T{int(datetime.now().timestamp() * 1000)}"


class UpdateTask(BaseModel):

    class Task(BaseModel):
        title: str
        description: str
        priority: int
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

    def _valdiate(self, conn, ctx):
        task = entities.task.get_user_specific_tasks(conn.conn, ctx.id_user, self.code)

        if not task:
            raise TaskValidationException(f"Task {self.code} does not exist!")

        if task['id_user'] != ctx.id_user:
            raise ForbiddenActionException()


class DeleteTask(BaseModel):
    code: str

    def execute(self, ctx, session):
        entities.task.delete_task_by_code(session.conn, self.code)

    def _valdiate(self, conn, ctx):
        task = entities.task.get_user_specific_tasks(conn.conn, ctx.id_user, self.code)

        if not task:
            raise TaskValidationException(f"Task {self.code} does not exist!")
        if task['id_user'] != ctx.id_user:
            raise ForbiddenActionException()
