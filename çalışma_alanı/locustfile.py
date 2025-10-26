import time
from locust import HttpUser, task, between


class QuickstartUser(HttpUser):
    wait_time = between(1, 2)

    @task(5)
    def sub(self):
        for a in range(10):
            self.client.get(f"/sub?a={a}00&b=999", name = "ichi")
            time.sleep(0.5)
    
    @task(5)
    def mul(self):
        for a in range(10):
            self.client.get(f"/mul?a={a}00&b=999", name = "ni")
            time.sleep(0.5)
        
    @task(5)
    def secret(self):
        for a in range(10):
            time.sleep(0.5)
            self.client.get(f"/secret?X={a}", name = "go")
    
    @task(1)
    def add(self):
        for a in range(10):
            time.sleep(0.5)
            self.client.get(f"/add?a={a}00&b=999", name = "san")
            

    @task(5)
    def secret2(self):
        for a in range(10):
            self.client.get(f"/secret?X={a}", name = "shi")
            time.sleep(0.5)
    
    @task(5)
    def secret3(self):
        for a in range(10):
            self.client.get(f"/secret?X={a}", name = "roku")
            time.sleep(0.5)

    @task(10)
    def secret4(self):
        for a in range(10):
            self.client.get(f"/secret?X={a}", name = "shichi")
            time.sleep(0.5)