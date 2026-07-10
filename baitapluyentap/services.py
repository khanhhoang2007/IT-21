from sqlalchemy.orm import Session
from models import Team


def get_all(db: Session):
    return db.query(Team).all()


def get_by_id(db: Session, team_id: int):
    return db.query(Team).filter(Team.id == team_id).first()


def create_team(db: Session, team):
    new_team = Team(
        country_name=team.country_name,
        coach_name=team.coach_name,
        group_name=team.group_name,
        points=team.points,
    )

    db.add(new_team)
    db.commit()
    db.refresh(new_team)

    return new_team


def update_team(db: Session, old_team, new_team):
    old_team.country_name = new_team.country_name
    old_team.coach_name = new_team.coach_name
    old_team.group_name = new_team.group_name
    old_team.points = new_team.points

    db.commit()
    db.refresh(old_team)

    return old_team


def delete_team(db: Session, team):
    db.delete(team)
    db.commit()


def search_group(db: Session, keyword: str):
    return db.query(Team).filter(Team.group_name.like(f"%{keyword}%")).all()


def sort_points(db: Session, order="desc"):

    if order == "asc":
        return db.query(Team).order_by(Team.points.asc()).all()

    return db.query(Team).order_by(Team.points.desc()).all()
