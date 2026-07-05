from httpx import AsyncClient


async def test_create_task(client: AsyncClient) -> None:
    response = await client.post(
        "/tasks",
        json={
            "title": "Implement API",
            "description": "Create task endpoints",
        },
    )

    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 1
    assert data["title"] == "Implement API"
    assert data["description"] == "Create task endpoints"
    assert data["status"] == "todo"
    assert data["created_at"] is not None
    assert data["updated_at"] is not None


async def test_list_tasks_with_status_filter_and_pagination(
    client: AsyncClient,
) -> None:
    await client.post("/tasks", json={"title": "Todo task"})
    await client.post(
        "/tasks",
        json={"title": "Done task", "status": "done"},
    )
    await client.post("/tasks", json={"title": "Second todo task"})

    response = await client.get("/tasks?status=todo&limit=1&offset=1")

    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["title"] == "Second todo task"
    assert data[0]["status"] == "todo"


async def test_get_missing_task_returns_404(client: AsyncClient) -> None:
    response = await client.get("/tasks/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Task not found."


async def test_update_task(client: AsyncClient) -> None:
    create_response = await client.post("/tasks", json={"title": "Initial title"})
    task_id = create_response.json()["id"]

    response = await client.patch(
        f"/tasks/{task_id}",
        json={
            "title": "Updated title",
            "description": "Updated description",
            "status": "in_progress",
        },
    )

    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated title"
    assert data["description"] == "Updated description"
    assert data["status"] == "in_progress"


async def test_delete_task(client: AsyncClient) -> None:
    create_response = await client.post("/tasks", json={"title": "Task to delete"})
    task_id = create_response.json()["id"]

    delete_response = await client.delete(f"/tasks/{task_id}")
    get_response = await client.get(f"/tasks/{task_id}")

    assert delete_response.status_code == 204
    assert get_response.status_code == 404
