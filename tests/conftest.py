import pytest
import os
from werkzeug.security import generate_password_hash
import sys
sys.path.insert(
    0,
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            ".."
        )
    )
)
from app import create_app, db
from app.models import Team, User, Doc
@pytest.fixture()
def app():

    app = create_app(
        {
            "TESTING": True,
            "JWT_SECRET_KEY": "Trae-Young-011-Was-Once-My-Goat-Confirmed-This-is-True_TY11",
            "SQLALCHEMY_DATABASE_URI":
                "sqlite:///:memory:"
        }
    )
    with app.app_context():

        db.create_all()
        sales = Team(teamname="Sales Team")

        backend = Team(teamname="Backend Team")

        frontend = Team(teamname="Frontend Team")

        db.session.add_all(
            [sales, backend, frontend]
        )

        db.session.flush()
        backend_user = User(
            username="orea07",
            password=generate_password_hash(
                "password1123"
            ),
            team_id=backend.id
        )
        db.session.add(backend_user)
        backend_doc = Doc(
            title="API_Doc",
            content="Backend doc",
            team_id=backend.id
        )

        frontend_doc = Doc(
            title="shared_frontend_doc",
            content="Frontend doc",
            team_id=frontend.id
        )

        sales_doc = Doc(
            title="secret_sales_doc",
            content="Sales doc",
            team_id=sales.id
        )

        db.session.add_all(
            [
                backend_doc,
                frontend_doc,
                sales_doc
            ]
        )
        print("Seeding Complete.")

        db.session.commit()
        yield app
        db.session.remove()
        db.drop_all()
        
@pytest.fixture()
def client(app):
    return app.test_client()

@pytest.fixture()
def token(client):

    response = client.post(
        "/login",
        json={
            "username": "orea07",
            "password": "password1123"
        }
    )

    return response.get_json()[
        "access_token"
    ]
@pytest.fixture()
def auth_headers(token):

    return {
        "Authorization":
            f"Bearer {token}"
    }