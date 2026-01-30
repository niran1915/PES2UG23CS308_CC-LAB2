from locust import HttpUser, task, between
import random

class EventsUser(HttpUser):
    wait_time = between(1, 5)

    @task
    def view_events(self):
        # 1. Parameterize the user ID to simulate different users
        user_id = random.randint(1, 1000)
        
        # 2. Use 'name' to group all these requests under one label in the UI
        # 3. Use 'catch_response' to validate the actual data returned
        with self.client.get(
            f"/events?user=user_{user_id}", 
            name="/events?user=[id]", 
            catch_response=True
        ) as response:
            if response.status_code == 200:
                # 4. Extra optimization: ensure the response isn't empty or an error message
                if "error" in response.text:
                    response.failure("Got 200 but page contains error message")
                else:
                    response.success()
            else:
                response.failure(f"Failed with status: {response.status_code}")
