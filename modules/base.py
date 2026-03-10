from abc import ABC, abstractmethod

class ProtocolTesterBase(ABC):
    def __init__(self, target, port, timeout):
        self.target = target
        self.port = port
        self.timeout = timeout
        
    @abstractmethod
    def test_auth(self, username, password):
        """
        Tests authentication against the target.
        Must return a tuple (bool, str) representing (success, message).
        """
        pass
