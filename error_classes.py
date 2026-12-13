class ItemError(Exception):

    def __init__(self,message):
        super().__init__(message)

class BallError(ItemError):

    def __init__(self,message):
        super().__init__(message)

class NoneRadiusError(BallError):

    def __init__(self):
        super().__init__("A Ball Object was initialized with no Radius")