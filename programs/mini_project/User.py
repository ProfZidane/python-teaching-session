class User:
    def __init__(self, name: str):
        self.name = name
        self.user_id = id(self)

    
    def __str__(self):
        return f"User: {self.name}, ID: {self.user_id}"
    
    