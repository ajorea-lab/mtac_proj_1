from app import create_app 
from app import db
from app.models import( User, Team, Doc)
from werkzeug.security import generate_password_hash
app = create_app()

with app.app_context():
    db.drop_all()
    print("Previous database dropped. Creating new database...")
    db.create_all()
    print("Successfull databse creation. Seeding initial data...")

    sales = Team(teamname = "Sale Team")
    backend = Team(teamname = "Backend Team")
    frontend = Team(teamname = "Frontend Team")

    db.session.add_all([sales, backend, frontend])
    db.session.commit()

   

    user1 = User(
        username = "orea07",
        password = generate_password_hash("password1123"),
        team_id = backend.id
    )
    user2 = User(
        username = "harry12",
        password = generate_password_hash("password1223"),
        team_id = frontend.id
    )
    user3 = User(
        username = "felicia01",
        password = generate_password_hash("password1233"),
        team_id = sales.id
    )
    db.session.add_all([user1, user2, user3])
    documents = [
        Doc(
            title = "API_Doc",
            content = "This is API documentation. Very important, I think.",
            team_id = backend.id
        ),
        Doc(
            title = "shared_frontend_doc",
            content = "UI stuff. Might be useful. Not shared, yet.",
            team_id = frontend.id
        ),
        Doc(
            title = "secret_sales_doc",
            content = "shhhh",
            team_id = sales.id
        ),
    ]
    db.session.add_all(documents)
    db.session.commit()

    print("Seeding Done.")