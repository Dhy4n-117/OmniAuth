import paramiko
import socket
from .base import ProtocolTesterBase

class Tester(ProtocolTesterBase):
    def test_auth(self, username, password):
        client = paramiko.SSHClient()
        client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        try:
            client.connect(
                self.target,
                port=self.port,
                username=username,
                password=password,
                timeout=self.timeout,
                banner_timeout=self.timeout,
                auth_timeout=self.timeout
            )
            client.close()
            return True, "Success"
        except paramiko.AuthenticationException:
            return False, "Authentication failed"
        except socket.timeout:
            return False, "Connection timed out"
        except paramiko.ssh_exception.NoValidConnectionsError:
            return False, "Unable to connect to port"
        except paramiko.ssh_exception.SSHException as e:
            # Server might drop connection if too many attempts
            return False, f"SSH Exception: {e}"
        except Exception as e:
            return False, f"Unknown error: {e}"
        finally:
            client.close()
