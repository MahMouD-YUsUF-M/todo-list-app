from fastapi import APIRouter
from fastapi.params import Depends
from starlette.requests import Request

from libtodolist import domain
from libtodolist.context import RequestContext
from libtodolist.db_session import TodolistSession
from libtodolist.messages.task import GetTaskResponse, ResponseBaseModel
from .dependencies import get_request_context

router = APIRouter()


@router.get('')
def get_tasks(
    ctx: RequestContext = Depends(get_request_context),
):
    with TodolistSession() as session:
        tasks = domain.task.GetTasks().execute(ctx, session)

    return GetTaskResponse(success=True, data=tasks)


@router.get('/{code}')
def get_task(
    msg: domain.task.GetTaskByCode = Depends(),
    ctx: RequestContext = Depends(get_request_context),
):
    with TodolistSession() as session:
        tasks = msg.execute(ctx, session)

    return GetTaskResponse(success=True, data=tasks)


@router.post('/')
def create_task(msg: domain.task.AddTask, ctx: RequestContext = Depends(get_request_context)):
    with TodolistSession() as session:
        msg.execute(ctx, session)

    return ResponseBaseModel(success=True, message="Task added successfully!")


@router.put('/{code}')
def update_task(
    msg: domain.task.UpdateTask = Depends(),
    ctx: RequestContext = Depends(get_request_context),
):
    with TodolistSession() as session:
        msg.execute(ctx, session)

    return ResponseBaseModel(success=True, message="Task updated successfully!")


@router.delete('/{code}')
def delete_task(
    msg: domain.task.DeleteTask = Depends(),
    ctx: RequestContext = Depends(get_request_context),
):
    with TodolistSession() as session:
        msg.execute(ctx, session)

    return ResponseBaseModel(success=True, message="Task deleted successfully!")
