class Host:
    def __init__(self, host_id, name):
        self.host_id = host_id
        self.name = name

    def greet(self):
        print(f"Host {self.name} (id={self.host_id})")