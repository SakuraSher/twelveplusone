import logging
from fastapi import FastAPI, Depends, HTTPException, Header, Request
from sqlalchemy.orm import Session
from authlib.integrations.httpx_client import AsyncOAuth2Client
from authlib.jose import jwt, JsonWebKey

from .config import settings
from .database import get_db, engine, Base
from .models import LoginLog
from .schemas import SSHLoginRequest, HealthResponse

# Initialize DB
Base.metadata.create_all(bind=engine)

# Structured JSON Logger
logging.basicConfig(
    level=settings.log_level,
    format='{"time": "%(asctime)s", "level": "%(levelname)s", "service": "auth", "message": "%(message)s"}'
)
logger = logging.getLogger(__name__)

app = FastAPI(title="Auth Service", version="1.0.0")

# Okta JWKS Client
async def get_okta_jwks():
    async with AsyncOAuth2Client() as client:
        resp = await client.get(f"https://{settings.okta_domain}/oauth2/default/v1/keys")
        resp.raise_for_status()
        return resp.json()

async def verify_okta_token(authorization: str = Header(...)):
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Invalid authorization header")
    token = authorization.split(" ", 1)[1]
    
    try:
        jwks = await get_okta_jwks()
        claims = jwt.decode(token, JsonWebKey.import_key_set(jwks))
        claims.validate()
        
        if claims["iss"] != settings.okta_issuer or claims["aud"] != settings.okta_audience:
            raise HTTPException(status_code=401, detail="Invalid token issuer or audience")
            
        return claims
    except Exception as e:
        logger.error(f"Token validation failed: {str(e)}")
        raise HTTPException(status_code=401, detail="Invalid or expired token")

@app.get("/health", response_model=HealthResponse)
def health_check():
    return {"status": "healthy", "service": "auth-service"}

@app.post("/login/ssh")
def log_ssh_login(request: SSHLoginRequest, db: Session = Depends(get_db)):
    log = LoginLog(user_id="ssh_user", login_type="SSH", ip_address=request.ip_address)
    db.add(log)
    db.commit()
    logger.info(f"SSH Login logged | fingerprint: {request.ssh_fingerprint} | ip: {request.ip_address}")
    return {"status": "success", "message": "SSH login logged"}

@app.get("/verify")
async def verify_user(claims: dict = Depends(verify_okta_token), db: Session = Depends(get_db)):
    log = LoginLog(user_id=claims.get("sub"), login_type="OKTA", ip_address="127.0.0.1") # In prod, get from X-Forwarded-For
    db.add(log)
    db.commit()
    logger.info(f"Okta Login verified | user: {claims.get('sub')}")
    return {"status": "verified", "user": claims.get("sub"), "email": claims.get("email")}
