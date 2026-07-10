from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import models
import service

from database import engine, get_db
from schemas import TeamCreate, TeamResponse

models.Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/")
def home():
    return {"message": "World Cup API is running"}


@app.get("/teams", response_model=list[TeamResponse])
def get_teams(db: Session = Depends(get_db)):
    return service.get_all(db)


@app.get("/teams/{team_id}", response_model=TeamResponse)
def get_team(team_id: int, db: Session = Depends(get_db)):
    team = service.get_by_id(db, team_id)

    if not team:
        raise HTTPException(status_code=404, detail="Team not found")

    return team


@app.post("/teams", response_model=TeamResponse)
def create_team(team: TeamCreate, db: Session = Depends(get_db)):
    return service.create_team(db, team)


@app.put("/teams/{team_id}", response_model=TeamResponse)
def update_team(team_id: int, new_team: TeamCreate, db: Session = Depends(get_db)):

    old_team = service.get_by_id(db, team_id)

    if not old_team:
        raise HTTPException(status_code=404, detail="Team not found")

    return service.update_team(db, old_team, new_team)


@app.delete("/teams/{team_id}")
def delete_team(team_id: int, db: Session = Depends(get_db)):

    team = service.get_by_id(db, team_id)

    if not team:
        raise HTTPException(status_code=404, detail="Team not found")

    service.delete_team(db, team)

    return {"message": "Delete successfully"}


@app.get("/teams/search", response_model=list[TeamResponse])
def search_team(group_name: str, db: Session = Depends(get_db)):

    return service.search_group(db, group_name)


@app.get("/teams/sort", response_model=list[TeamResponse])
def sort_team(order: str = "desc", db: Session = Depends(get_db)):

    return service.sort_points(db, order)
