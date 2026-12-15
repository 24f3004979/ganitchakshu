# Exceptions index

class WrongPathPassed(Exception):
    def __init__(self):
        super().__init__('Wrong path provided')