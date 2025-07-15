# Todolist APIs

---

## Header Parameters

The following header parameters are required across all APIs:

|  Parameter  |  Type  | Required |          Description           |
|:-----------:|:------:|:--------:|:------------------------------:|
| X-User-Code | String |   Yes    | Unique identifier for the user |

---

## List of APIs

1. [Get Categories](#get-categories)
2. [Add Category](#add-category)
3. [Update Category](#update-category)
4. [Delete Category](#delete-category)
5. [Get Task](#get-task)
6. [Add Task](#add-task)
7. [Update Task](#update-task)
8. [Delete Task](#delete_task)

---

## Get Categories

- This API returns a list of all categories belonging to the authenticated user.
- Categories are filtered by authenticated user and only active categories are returned.

### Endpoint

```http request
GET /v1/categories
```

### Query Parameters

None

### Response

```json
{
  "success": true,
  "code": 200,
  "message": "",
  "data": [
    {
      "code": "C1642123456789",
      "label": "Work"
    },
    {
      "code": "C1642123456790",
      "label": "Personal"
    },
    {
      "code": "C1642123456791",
      "label": "Shopping"
    }
  ]
}
```

### Error Response

```json
{
  "success": false,
  "code": 500,
  "message": "Sorry, something went wrong on our side"
}
```

---

## Add Category

- This API creates a new category for the authenticated user.
- The category label must be alphanumeric.
- A unique category code is automatically generated based on the current timestamp.

### Endpoint

```http request
POST /v1/categories
```

### Request Body Parameters

| Parameter |  Type  | Required |                   Description                    |
|:---------:|:------:|:--------:|:------------------------------------------------:|
|   label   | String |   Yes    | Category label (must be alphanumeric characters) |

### Payload

```json
{
  "label": "Work"
}
```

### Response

```json
{
  "success": true,
  "code": 200,
  "message": "Category added successfully!",
  "data": {}
}
```

### Error Response

```json
{
  "success": false,
  "code": 400,
  "message": "label must be alphanumeric"
}
```

---

## Update Category

- This API updates an existing category belonging to the authenticated user.
- Users can only update categories they own.
- The category must exist and be active.

### Endpoint

```http request
PUT /v1/categories/{code}
```

### Path Parameters

| Parameter |  Type  | Required |         Description         |
|:---------:|:------:|:--------:|:---------------------------:|
|   code    | String |   Yes    | Unique code of the category |

### Request Body Parameters

| Parameter |  Type  | Required |    Description     |
|:---------:|:------:|:--------:|:------------------:|
|   label   | String |   Yes    | New category label |

### Payload

```json
{
  "label": "Work Tasks"
}
```

### Response

```json
{
  "success": true,
  "code": 200,
  "message": "Category updated successfully!",
  "data": {}
}
```

### Error Response

```json
{
  "success": false,
  "code": 400,
  "message": "Category C1642123456789 does not exist!"
}
```

```json
{
  "success": false,
  "code": 403,
  "message": "Forbidden action"
}
```

---

## Delete Category

- This API deletes a category belonging to the authenticated user.
- Users can only delete categories they own.
- The category must exist and be active.

### Endpoint

```http request
DELETE /v1/categories/{code}
```

### Path Parameters

| Parameter |  Type  | Required |         Description         |
|:---------:|:------:|:--------:|:---------------------------:|
|   code    | String |   Yes    | Unique code of the category |

### Response

```json
{
  "success": true,
  "code": 200,
  "message": "Category deleted successfully!",
  "data": {}
}
```

### Error Response

```json
{
  "success": false,
  "code": 400,
  "message": "Category C1642123456789 does not exist!"
}
```

```json
{
  "success": false,
  "code": 403,
  "message": "Forbidden action"
}
```

---
## Get Task

- This API returns a list of all tasks belonging to the authenticated user or a specific task .
- Tasks are filtered by authenticated user and only active tasks are returned.

### End Point

```http request
GET /v1/tasks
```

### Path Parameters

| Parameter |  Type  | Required |       Description       |
|:---------:|:------:|:--------:|:-----------------------:|
|   code    | String |    No    | Unique code of the task |

### Query Parameters

None

### Response 

#### For all tasks
```json
{
  "success": true,
  "code": 200,
  "message": "",
  "data": [
    {
      "code": "C1642123456789",
      "title": "Task 1",
      "description": "",
      "priority": "2",
      "category":
      {
      "code": "C13095328975", 
      "label": "Work"
      },
      "status":{
        "code": "C1309534375", 
        "label": "Pending"
      },
      "due_date": "20/8/2025"
    },
     {
      "code": "C164223489",
      "title": "Task 1",
      "description": "",
      "priority": "3",
      "category":
      {
      "code": "C13095452975", 
      "label": "Home"
      },
      "status":{
        "code": "C1309534375", 
        "label": "Frozen"
      },
      "due_date": "20/8/2022"
    }
  ]
}
```

#### For specific task

```json
{
  "success": true,
  "code": 200,
  "message": "",
  "data": [
    {
      "code": "C1642123456789",
      "title": "Task 1",
      "description": "",
      "priority": "1",
      "category":
      {
      "code": "C13095328975", 
      "label": "Work"
      },
      "status":{
        "code": "C1309534375", 
        "label": "Pending"
      },
      "due_date": "20/8/2025"
    }
  ]
}
```

### Error Response

```json
{
  "success": false,
  "code": 500,
  "message": "Sorry, something went wrong on our side"
}
```


### Error Response

#### For specific task

```json
{
  "success": false,
  "code": 403,
  "message": "Sorry, task not found"
}
```

---

## Add Task

- This API creates a new task for the authenticated user.
- A unique task code is automatically generated based on the current timestamp.

### Endpoint

```http request
POST /v1/task
```

### Request Body Parameters

|   Parameter   |  Type  | Required |          Description          |
|:-------------:|:------:|:--------:|:-----------------------------:|
| category_code | String |   Yes    |              ...              |
|     title     | String |   Yes    |     the title of the task     |
|  description  | String |    No    | the description  of the task  |
|   priority    |  Int   |   Yes    |   the priority  of the task   |
|   due_date    |  Date  |   Yes    | the Date which task ended at  |
|  status_code  | String |   Yes    |              ..               |

### Payload

```json
{
  "category_code": "C123432",
  "title": "Task 1",
  "description ": "",
  "priority": "2",
  "dua_date": "30/8/2020",
  "status_code": "C124325"
}
```

### Response

```json
{
  "success": true,
  "code": 200,
  "message": "Task added successfully!",
  "data": {}
}
```

### Error Response

```json
{
  "success": false,
  "code": 400,
  "message": "title can't be empty"
}
```

---

## Update Task

- This API updates an existing task belonging to the authenticated user.
- Users can only update task they own.
- The task must exist and be active.


### End Point

```http request
PUT /v1/task/{code}
```

### Path Parameters

| Parameter |  Type  | Required |       Description       |
|:---------:|:------:|:--------:|:-----------------------:|
|   code    | String |   Yes    | Unique code of the task |


### Request Body Parameters

|   Parameter   |  Type  | Required |           Description            |
|:-------------:|:------:|:--------:|:--------------------------------:|
| category_code | String |    NO    |        New category_code         |
|     title     | String |    NO    |    the  New title of the task    |
|  description  | String |    No    | the New description  of the task |
|   priority    |  Int   |    NO    |  the New priority  of the task   |
|   due_date    |  Date  |    NO    | the New Date which task ended at |
|  status_code  | String |    NO    |         New status_code          |

### Payload

```json
{
  "category_code": "C123432",
  "title": "Task 1",
  "description ": "",
  "priority": "2",
  "dua_date": "30/8/2020",
  "status_code": "C124325"
}
```

### Response

```json
{
  "success": true,
  "code": 200,
  "message": "Task updated successfully!",
  "data": {}
}
```

### Error Response

```json
{
  "success": false,
  "code": 403,
  "message": "there is no category with this code "
}
```

```json
{
  "success": false,
  "code": 403,
  "message": "there date was ended "
}
```

```json
{
  "success": false,
  "code": 500,
  "message": "Sorry, something went wrong on our side"
}
```

## Delete Task

- This API deletes a task belonging to the authenticated user.
- Users can only delete tasks they own.
- The task must exist and be active.

```http request
DELETE  /v1/task/{code}
```

### Path Parameters

| Parameter |  Type  | Required |       Description       |
|:---------:|:------:|:--------:|:-----------------------:|
|   code    | String |   Yes    | Unique code of the task |


### Response

```json
{
  "success": true,
  "code": 200,
  "message": "Task deleted successfully!",
  "data": {}
}
```

### Error Response

```json
{
  "success": false,
  "code": 400,
  "message": "Task C16421d34789 does not exist!"
}
```

```json
{
  "success": false,
  "code": 403,
  "message": "Forbidden action"
}
```

---














