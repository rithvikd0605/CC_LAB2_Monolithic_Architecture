from locust import FastHttpUser, task, between
import random

class OptimizedEventsUser(FastHttpUser):
    # FastHttpUser is significantly more efficient than HttpUser
    wait_time = between(1, 2)
    
    # Pre-load or define test data source logic here if needed
    
    @task
    def view_my_events(self):
        # 1. Dynamic Data: Avoid caching hits by using random user IDs
        user_id = random.randint(1, 10000)
        
        # 2. Context Manager & Validation: Catch errors and validate response
        # 3. Request Grouping: Use 'name' so statistics aggregate correctly
        with self.client.get(
            f"/my-events?user=user_{user_id}", 
            name="/my-events", 
            catch_response=True
        ) as response:
            
            if response.status_code == 200:
                # Optional: specific content check
                if "events" not in response.text:
                    response.failure("Response missing 'events' key")
            else:
                response.failure(f"Got status {response.status_code}")