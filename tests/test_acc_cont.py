#TEST 1- HEALTH ROUTE
def test_home_route(client):
    response = client.get("/")
    assert response.status_code == 200
#TEST 2- SUCCESSFULL LOGIN
def test_login_success(client):

    response = client.post(
        "/login",
        json={
            "username": "orea07",
            "password": "password1123"
        }
    )

    assert response.status_code == 200

    assert "access_token" in \
        response.get_json()
#TEST 3- LOGIN FAILURE
def test_login_failure(client):

    response = client.post(
        "/login",
        json={
            "username": "orea07",
            "password": "wrongpassword"
        }
    )

    assert response.status_code == 401
#TEST 4- VERIFY JWT 
def test_missing_token(client):
    response = client.get("/baseline/docs/1")
    assert response.status_code == 401

#TEST 5- BASELINE
def test_baseline(client,auth_headers):
    response = client.get("/baseline/docs/2",headers=auth_headers)
    assert response.status_code == 200
#TEST 6- HARDENED
def test_hardened(client, auth_headers):
    response = client.get("/secure/docs/2", headers = auth_headers)
    assert response.status_code == 404
#TEST 7- TEAM
def test_filtered(client, auth_headers):
    response = client.get("/filtered/docs", headers = auth_headers)
    assert response.status_code == 200
