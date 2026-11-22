
import os

from locust import HttpUser, task, between
from locust.exception import StopUser


# -----------------------------------------
# Authentication helper
# -----------------------------------------

class AuthenticatedStudyBuddyUser(HttpUser):
    abstract = True
    wait_time = between(1, 3)

    username_env = ""
    password_env = ""

    def on_start(self):
        username = os.getenv(self.username_env)
        password = os.getenv(self.password_env)

        if not username or not password:
            print(
                f"MISSING CREDENTIALS: {self.username_env}",
                flush=True
            )
            raise StopUser()

        try:
            response = self.client.post(
                "/api/token/",
                json={
                    "email": username,
                    "password": password,
                },
                name="/api/token/ [Login]",
            )

            print(
                f"LOGIN DEBUG | User: {username} "
                f"| Status: {response.status_code} "
                f"| Error: {response.error!r} "
                f"| Response: {response.text[:300]!r}",
                flush=True
            )

            if response.status_code != 200:
                raise StopUser()

            access_token = response.json().get("access")

            if not access_token:
                print(
                    f"ACCESS TOKEN MISSING: {username}",
                    flush=True
                )
                raise StopUser()

            self.client.headers.update({
                "Authorization": f"Bearer {access_token}"
            })

        except StopUser:
            raise
        except Exception as exc:
            print(
                f"AUTHENTICATION EXCEPTION: {username}: {exc!r}",
                flush=True
            )
            raise StopUser()


# -----------------------------------------
# Normal User Scenario
# -----------------------------------------

class NormalUserScenario(AuthenticatedStudyBuddyUser):

    username_env = "SB_USER_USERNAME"
    password_env = "SB_USER_PASSWORD"

    @task(5)
    def get_rooms(self):
        self.client.get("/api/rooms/", name="/api/rooms/")

    @task(4)
    def get_topics(self):
        self.client.get("/api/topics/", name="/api/topics/")

    @task(4)
    def get_home(self):
        self.client.get("/api/home/", name="/api/home/")

    @task(3)
    def get_activity(self):
        self.client.get("/api/activity/", name="/api/activity/")

    @task(3)
    def get_users(self):
        self.client.get("/api/users/", name="/api/users/")

    @task(2)
    def get_roles(self):
        self.client.get("/api/roles/", name="/api/roles/")

    @task(2)
    def check_admin_access(self):

        with self.client.get(
            "/api/admin/dashboard/",
            name="/api/admin/dashboard/ [RBAC]",
            catch_response=True,
        ) as response:

            if response.status_code == 403:
                response.success()
            else:
                response.failure(
                    f"Expected 403, received {response.status_code}"
                )


# -----------------------------------------
# Root Admin Scenario
# -----------------------------------------

class RootAdminScenario(AuthenticatedStudyBuddyUser):

    username_env = "SB_ADMIN_USERNAME"
    password_env = "SB_ADMIN_PASSWORD"

    @task(5)
    def admin_dashboard(self):
        self.client.get(
            "/api/admin/dashboard/",
            name="/api/admin/dashboard/",
        )

    @task(4)
    def admin_rooms(self):
        self.client.get(
            "/api/admin/rooms/",
            name="/api/admin/rooms/",
        )

    @task(4)
    def admin_users(self):
        self.client.get(
            "/api/admin/users/",
            name="/api/admin/users/",
        )

    @task(3)
    def admin_topics(self):
        self.client.get(
            "/api/admin/topics/list/",
            name="/api/admin/topics/list/",
        )

    @task(2)
    def admin_topic_management(self):
        self.client.get(
            "/api/admin/topics/",
            name="/api/admin/topics/",
        )
