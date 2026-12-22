import os

import pytest

from lesson_08.projects_api import ProjectsApi


base_url = "https://ru.yougile.com/api-v2"
token = os.getenv("YOUGILE_TOKEN")
missing_id = "00000000-0000-0000-0000-000000000000"

pytestmark = pytest.mark.skipif(
    not token, reason="Не задана переменная окружения YOUGILE_TOKEN")

api = ProjectsApi(base_url, token)


@pytest.fixture
def project():
    resp = api.create_project("Autotest project")
    project_id = resp.json()["id"]
    yield project_id
    api.update_project(project_id, deleted=True)


def test_create_project_positive():
    title = "Autotest create"
    resp = api.create_project(title)
    project_id = resp.json()["id"]
    try:
        assert resp.status_code == 201
        assert project_id

        created = api.get_project(project_id).json()
        assert created["title"] == title
    finally:
        api.update_project(project_id, deleted=True)


def test_create_project_negative_no_title():
    resp = api.create_project()

    assert resp.status_code == 400
    assert "message" in resp.json()


def test_update_project_positive(project):
    new_title = "Autotest updated"

    resp = api.update_project(project, title=new_title)

    assert resp.status_code == 200
    assert resp.json()["id"] == project
    assert api.get_project(project).json()["title"] == new_title


def test_update_project_negative_not_found():
    resp = api.update_project(missing_id, title="Autotest updated")

    assert resp.status_code == 404
    assert "message" in resp.json()


def test_get_project_positive(project):
    resp = api.get_project(project)
    body = resp.json()

    assert resp.status_code == 200
    assert body["id"] == project
    assert body["title"] == "Autotest project"


def test_get_project_negative_not_found():
    resp = api.get_project(missing_id)

    assert resp.status_code == 404
    assert "message" in resp.json()
