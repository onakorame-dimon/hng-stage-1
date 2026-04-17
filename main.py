from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "API is running"}

@app.get("/health")
async def get_health():
    return {"message": "Healthy"}

@app.get("/me")
async def get_me():
    return {
  "name": "Dimon Onakorame",
  "email": "dimonjerry@gmail.com",
  "github": " https://github.com/onakorame-dimon"
}


