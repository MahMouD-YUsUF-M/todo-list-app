from jsql import sql

from libtodolist.data.models import tables
from libutil.sqlutil import insert_row


def get_all_user_tasks(conn, id_user):
    return sql(
        conn,
        '''
        SELECT t.code,
               t.title,
        
        
               c.code  AS category_code,
               c.label AS category_label,
        
               s.code  AS status_code,
               s.label AS status_label
        
        FROM task AS t
                 INNER JOIN category AS c ON t.id_category = c.id_category
        
                 INNER JOIN status AS s ON t.id_status = s.id_status
        
        WHERE t.id_user = :id_user
          AND t.is_active = 1 
        ''',
        id_user=id_user,
    ).dicts()


def get_user_specific_task(conn, id_user, code):
    return sql(
        conn,
        '''
        SELECT t.code,
               t.title,
               t.description,
               t.priority,

               c.code  AS category_code,
               c.label AS category_label,

               s.code  AS status_code,
               s.label AS status_label

        FROM task AS t
                 INNER JOIN category AS c ON t.id_category = c.id_category

                 INNER JOIN status AS s ON t.id_status = s.id_status

        WHERE t.id_user = :id_user
          AND t.is_active = 1
          AND t.code = :code
        ''',
        id_user=id_user,
        code=code,
    ).dict()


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


from jinja2 import Template


def update_task(conn, id_user, code, title=None, description=None, priority=None, id_category=None, id_status=None):
    template = Template(
        '''
        {% set fields = [] %}
        {% if title is not none %} {% set _ = fields.append("title = :title") %} {% endif %}
        {% if description is not none %} {% set _ = fields.append("description = :description") %} {% endif %}
        {% if priority is not none %} {% set _ = fields.append("priority = :priority") %} {% endif %}
        {% if id_category is not none %} {% set _ = fields.append("id_category = :id_category") %} {% endif %}
        {% if id_status is not none %} {% set _ = fields.append("id_status = :id_status") %} {% endif %}
        UPDATE task
        SET {{ fields | join(", ") }}
        WHERE code = :code AND id_user = :id_user
    '''
    )

    rendered_sql = template.render(
        title=title, description=description, priority=priority, id_category=id_category, id_status=id_status
    )

    return sql(
        conn,
        rendered_sql,
        code=code,
        id_user=id_user,
        id_category=id_category,
        id_status=id_status,
        title=title,
        description=description,
        priority=priority,
    )


def delete_task_by_code(conn, id_user, code):
    sql(
        conn,
        '''
        DELETE
        FROM task
        WHERE code = :code
          AND id_user = :id_user  
               ''',
        code=code,
        id_user=id_user,
    )
