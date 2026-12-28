class Singleton:
    instance = None
    val = None
    # In python consider this method as the 'getInstance'
    def __new__(cls):
        if cls.instance:
            return cls.instance
        else:
            cls.instance = super(Singleton, cls).__new__(cls)
            return cls.instance

    def getValue(self) -> str:
        return self.val

    def setValue(self, value: str):
        self.val = value
