import requests


class ProjectsApi:
    def __init__(self, url, token) -> None:
        self.url = url
        self.headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        }

    def create_project(self, title=None, users=None):
        project = {}
        if title is not None:
            project["title"] = title
        if users is not None:
            project["users"] = users
        return requests.post(self.url + '/projects',
                             json=project,
                             headers=self.headers,
                             timeout=10)

    def update_project(self, project_id, title=None, deleted=None):
        project = {}
        if title is not None:
            project["title"] = title
        if deleted is not None:
            project["deleted"] = deleted
        return requests.put(self.url + '/projects/' + str(project_id),
                            json=project,
                            headers=self.headers,
                            timeout=10)

    def get_project(self, project_id):
        return requests.get(self.url + '/projects/' + str(project_id),
                            headers=self.headers,
                            timeout=10)
