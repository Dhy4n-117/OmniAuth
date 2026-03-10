import ftplib
import socket
from .base import ProtocolTesterBase

class Tester(ProtocolTesterBase):
    def test_auth(self, username, password):
        try:
            ftp = ftplib.FTP()
            # Set timeout
            ftp.timeout = self.timeout
            ftp.connect(self.target, self.port)
            ftp.login(user=username, passwd=password)
            ftp.quit()
            return True, "Success"
        except ftplib.error_perm:
            # 530 Login incorrect (Authentication failed)
            return False, "Authentication failed"
        except (socket.timeout, TimeoutError):
            return False, "Connection timed out"
        except ConnectionRefusedError:
            return False, "Connection refused"
        except Exception as e:
            return False, f"Error: {e}"
