from flask import Flask, request, jsonify, Blueprint
from flask_jwt_extended import get_jwt, get_jwt_identity, jwt_required, create_access_token
from werkzeug.security import check_password_hash
from .models import Doc, User, Team

api = Blueprint(
    'api', __name__
)
@api.get("/")
def home():
    return jsonify(
        {
        "status": "running",
        "application": "MTAC API"
        }
    ), 200

@api.get("/get-user/<int:user_id>")
def get_user(user_id):
    user_data = {
        "user_id": user_id,
        "name": "John Doe",
        "email": "john.doe@example.com"
    }
    # get query parameter
    extra = request.args.get("extra")
    if extra:
        user_data["extra"] = extra
    # returns user data and code 200
    return jsonify(user_data), 200

    #post request
@api.post("/login")
def login():
    body = request.get_json(silent = True) or {}
    username = body.get("username")
    password = body.get("password")

    if not username or not password:
        return jsonify(
            {"error": "Please enter your username and password." }
        ), 400
    # check for user existence
    user = User.query.filter_by(username = username).first()
    if user == None or not check_password_hash(user.password, password):
        return jsonify(
            {"error": "No matching records for inputted username and password."}
        ), 401
    access_token = create_access_token(
        identity = str(user.id),
        additional_claims = {
            "username": user.username,
            "team_id": user.team_id
        }
    )
    return jsonify(
        {
            "access_token": access_token,
            "user": {
                "id": user.id,
                "username": user.username,
                "team_id": user.team_id,
            "message": "Login succesful"
            },
        }
    ), 200
     
    
#Baseline Scenario    
@api.get("/baseline/docs/<int:doc_id>")
@jwt_required()
def get_document_baseline(doc_id):
    document = Doc.query.get(doc_id)

    if document is None:
        return jsonify(
            {"error": "Document can't be found"}
        ), 404
    # Baseline: request authenticated; document ownership is not verified
    return jsonify(
        {
            "id": document.id,
            "title": document.title,
            "content": document.content,
            "team_id": document.team_id,
        }
    ), 200

#Hardened Scenario
@api.get("/secure/docs/<int:doc_id>")
@jwt_required()
def get_document_secure(doc_id):
    claims = get_jwt()
    user_req_team_id = claims.get("team_id")
    document = Doc.query.filter_by(  #combined query is what prevents docs from other teams from being returned.
        id = doc_id, team_id = user_req_team_id,
    ).first()
    if user_req_team_id is None:
        return jsonify(
            {"error": "You are not currently assigned to a team. How... did you get in here exactly?"}
        ), 403
    if document is None:
        return jsonify(
            {"error": "Docuemnt does not exist"}
        ), 404
    
    return jsonify(
        {
            "id": document.id,
            "title": document.title,
            "content": document.content,
            "team_id": document.team,
        }
    ), 200

#Team- filtered Scenario
@api.get("/filtered/docs")
@jwt_required()
def list_docs():
    claims = get_jwt()
    user_req_team_id = claims.get("team_id")    
    documents = Doc.query.filter_by(team_id = user_req_team_id).all()

    return jsonify(
        [
            {
                "id": doc.id,
                "title": doc.title,
                "team_id": doc.team_id, 
            }
            for doc in documents
        ]
    ), 200
        




