# Import FastHttpUser for maximum performance
from locust import HttpUser, task, between, FastHttpUser

class MyEventsUser(FastHttpUser): # 1. Switched to FastHttpUser
    wait_time = between(1, 2)
    
    # 2. Pre-define headers to avoid re-calculating them every task
    headers = {"Accept-Encoding": "gzip, deflate"}

    @task
    def view_my_events(self):
        # 3. Using a name group prevents UI lag
        # 4. We keep the static user if you want to hit the server cache for speed
        self.client.get(
            "/my-events?user=locust_user", 
            headers=self.headers, 
            name="view_events"
        )
