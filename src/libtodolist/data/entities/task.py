from libtodolist.data.models import tables
from jsql import sql
from libutil.sqlutil import insert_row


def get_all_user_tasks(conn, id_user):
    return sql(
        conn,
        '''
        select T.code , T.title , T.description , T.priority, 
               C.code as Category_code,C.label Category_label , 
               S.code as Status_code, S.label as Status_label
        from task as T 
        join category as C on T.id_category = C.id_category
        join status as S on T.id_status = S.id_status 
            WHERE T.id_user = :id_user and T.is_active = 1 
        ''',
        id_user=id_user,
    ).dicts()


def get_user_specific_tasks(conn, id_user, code):
    return sql(
        conn,
        '''
        select T.code , T.title , T.description , T.priority, 
               C.code as Category_code,C.label Category_label , 
               S.code as Status_code, S.label as Status_label
        from task as T 
        join category as C on T.id_category = C.id_category
        join status as S on T.id_status = S.id_status 
            WHERE T.code=:code and T.id_user = :id_user and T.is_active = 1 
        ''',
        id_user=id_user,
        code=code,
    ).dicts()


def insert_task(conn, id_user, code, title, description, priority, id_category, id_status):
    row = {
        'code': code,
        'title': title,
        'description': description,
        'priority': priority,
        'id_user': id_user,
        'is_active': 1,
        'id_category': id_category,
        'id_status': id_status,
    }
    insert_row(conn, tables.Task, row)


def update_task(conn, id_user, code, title, description, priority, id_category, id_status):
    return sql(
        conn,
        '''
           UPDATE task 
           SET title = :title , description = :description , priority = :priority
           WHERE code = :code and id_user = :id_user and id_category = :id_category 
        ''',
        code=code,
        id_user=id_user,
        id_category=id_category,
        id_status=id_status,
        title=title,
        description=description,
        priority=priority,
    )


def delete_task_by_code(conn, id_user, code):
    return sql(
        conn,
        '''
               DELETE FROM task 
                   where code = :code and id_user = :id_user 
               ''',
        code=code,
        id_user=id_user,
    )
