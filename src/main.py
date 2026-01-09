import uvicorn
from fastapi import FastAPI
from src.api import endpoints
from src.db.session import engine
from src.db.base import Base
from src.db import models

app = FastAPI(title="IPRC Carbon Monitor API")
app.include_router(endpoints.router, prefix="/api")

@app.on_event("startup")
def startup():
    # create tables
    Base.metadata.create_all(bind=engine)

if __name__ == "__main__":
    uvicorn.run("src.main:app", host="0.0.0.0", port=8000, reload=True)
import uvicorn
from fastapi import FastAPI
from src.api import endpoints
from src.db.session import engine
from src.db.base import Base
from src.db import models

app = FastAPI(title="IPRC Carbon Monitor API")
app.include_router(endpoints.router, prefix="/api")

@app.on_event("startup")
def startup():
    # create tables
    Base.metadata.create_all(bind=engine)

if __name__ == "__main__":
    uvicorn.run("src.main:app", host="0.0.0.0", port=8000, reload=True)
import uvicorn
from fastapi import FastAPI
from src.api import endpoints
from src.db.session import engine
from src.db.base import Base
from src.db import models

app = FastAPI(title="IPRC Carbon Monitor API")
app.include_router(endpoints.router, prefix="/api")

@app.on_event("startup")
def startup():
    # create tables
    Base.metadata.create_all(bind=engine)

if __name__ == "__main__":
    uvicorn.run("src.main:app", host="0.0.0.0", port=8000, reload=True)
import uvicorn
from fastapi import FastAPI
from src.api import endpoints
from src.db.session import engine
from src.db.base import Base
from src.db import models

app = FastAPI(title="IPRC Carbon Monitor API")
app.include_router(endpoints.router, prefix="/api")

@app.on_event("startup")
def startup():
    # create tables
    Base.metadata.create_all(bind=engine)

if __name__ == "__main__":
    uvicorn.run("src.main:app", host="0.0.0.0", port=8000, reload=True)
