from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional
import pandas as pd
import csv

app = FastAPI()

# Enable CORS for all origins and GET requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"],
)

try:
    students_df = pd.read_csv("q-fastapi.csv")
except FileNotFoundError:
    students_df = pd.DataFrame(columns=['studentId', 'class'])


@app.get("/api")
def get_students(class_filter: Optional[List[str]] = Query(None, alias="class")):
    """
    Serves student data.
    - If no 'class' query parameter is provided, returns all students.
    - If 'class' query parameters are provided, returns students belonging
      to any of the specified classes.
    """
    if not class_filter:
        filtered_df = students_df
    else:
        filtered_df = students_df[students_df['class'].isin(class_filter)]
    return {"students": filtered_df.to_dict('records')}