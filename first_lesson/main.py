from fastapi import FastAPI
from first_lesson.views import router as tasks_router

app = FastAPI()
app.include_router(tasks_router)