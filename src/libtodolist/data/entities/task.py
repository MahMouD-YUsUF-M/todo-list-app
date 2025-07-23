from jsql import sql

from libtodolist.data.models import tables
from libutil.sqlutil import insert_row


def get_all_user_tasks(conn, id_user, code=None):
    return sql(
        conn,
        '''
    select t.code,
       t.title,
       t.description,
       t.priority,

       c.code  as Category_code,
       c.label as Category_label,

       s.code  as Status_code,
       s.label as Status_label

from task as t
         join category as c on t.id_category = c.id_category

         join status as s on t.id_status = s.id_status

WHERE t.id_user = :id_user
  and t.is_active = 1
           {% if code is not none %}
          AND code = :code
        {% endif %}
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


def update_task(conn, id_user, code, title=None, description=None, priority=None, id_category=None, id_status=None):
    return sql(
        conn,
        '''
        UPDATE task
        SET
            {%-
        set comma = joiner(", ") %}
            {%- if title is not none %}{{ comma() }} title = :title{% endif %}
            {%- if description is not none %}{{ comma() }} description = :description{% endif %}
            {%- if priority is not none %}{{ comma() }} priority = :priority{% endif %}
            {%- if id_category is not none %}{{ comma() }} id_category = :id_category{% endif %}
            {%- if id_status is not none %}{{ comma() }} id_status = :id_status{% endif %}
        WHERE code = :code AND id_user = :id_user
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
