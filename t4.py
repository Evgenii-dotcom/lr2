class Singleton:   
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance    

    def __init__(self, name=None):
        if not hasattr(self, 'initialized'):
            self.name = name
            self.initialized = True

class DatabaseConnection(Singleton):
    def __init__(self, connection_string=None):
        super().__init__()
        if not hasattr(self, 'connection_string'):
            self.connection_string = connection_string
            self.connected = False 

    def connect(self):
        if not self.connected:
            print(f"Подключаемся к базе: {self.connection_string}")
            self.connected = True
        return self.connected    

    def disconnect(self):
        if self.connected:
            print("Отключаемся от базы")
            self.connected = False



db1 = DatabaseConnection("postgresql://localhost:5432/mydb")
db2 = DatabaseConnection("mysql://localhost:3306/test")

print(f"db1 is db2: {db1 is db2}")

print(f"db1 connection_string: {db1.connection_string}")
print(f"db2 connection_string: {db2.connection_string}")

