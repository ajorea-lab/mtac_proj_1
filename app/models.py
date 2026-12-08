from . import db 

class Team(db.Model):
    id = db.Column(
        db.Integer, primary_key = True
    )
    teamname = db.Column(
        db.String(50), nullable = False
    )
class User(db.Model):
    id = db.Column(
        db.Integer, primary_key = True
    )
    username = db.Column(
        db.String(50), unique = True, nullable = False
    )
    password = db.Column(
        db.String(100)
    )
    team_id = db.Column(
        db.Integer,db.ForeignKey('team.id'), nullable = False
    )
class Doc(db.Model):
    id = db.Column(
        db.Integer, primary_key = True
    )
    title = db.Column(
        db.String(100)
    )
    content = db.Column(
        db.Text
    )
    team_id = db.Column(
        db.Integer, db.ForeignKey('team.id')
    )