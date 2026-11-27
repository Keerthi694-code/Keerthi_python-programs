class browser:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return  cls._instance
b1 = browser()
b2 = browser()
print(b1 is b2)       