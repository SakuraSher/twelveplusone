from pydantic import BaseModel

class SSHLoginRequest(BaseModel):
    ssh_fingerprint: str
    ip_address: str

class HealthResponse(BaseModel):
    status: str
    service: str
