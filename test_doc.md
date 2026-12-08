# **Test 1: Baseline**

This first test shall serve to establish a baseline for all future testing of this Flask API. To this end, a route has been established that will take GET requests from verified users to access specific documents from the database. This initial test will grant all requests to users who's credentials have been verified by the login procedures. It will not, however, check for document ownership from the user before granting this request.

1) **Baseline API route for getting documents**
   
   - Parameters:
     
     - Request authenticated
     
     - Vulnerbility Present: Document ownership not verified (on purpose)
       
       ```python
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
       ), 
       ```

2) **Testing process**
   
   1) Starting Flask
      
      ```powershell
      python .\run.py
      ```
   
   2) Health Route Check
      
      ```powershell
      Invoke-RestMethod http://localhost:5000/
      ```
      
      Output:
      
      ```powershell
      
      application status 
      ----------- ------ 
      MTAC API    running
      ```
   
   3) Login Test and the creation of authorization header
      
      ```powershell
      $body = @{
        username = "orea07"
        password = "password1123"
      } | ConvertTo-Json
      
      $response = Invoke-RestMethod `
        -Method Post `
        -Uri "http://localhost:5000/login" `
        -ContentType "application/json" `
        -Body $body
      
      $token = $response.access_token
      $response
      
      $headers = @{
        Authorization = "Bearer $token"
      }
      ```
      
      Output:
      
      ```powershell
      127.0.0.1 - - [07/Dec/2026 06:17:37] "POST /login HTTP/1.1" 200 -
      
      access_token
      ------------ 
      #not posted here#
      ```
   
   4) Testing of Vulnerable Doc route
      Doc 1:
      
      ```powershell
      Invoke-RestMethod `
        -Method Get `
        -Uri "http://localhost:5000/baseline/docs/1" `
        -Headers $headers
      ```
      
      Output:
      
      ```powershell
      
        content                                             id team_id title  
        -------                                             -- ------- -----  
        This is API documentation. Very important, I think.  1       2 API_Doc
      
        127.0.0.1 - - [07/Dec/2026 06:57:53] "GET /baseline/docs/1 HTTP/1.1" 200 -
      ```
      
      Doc 2:
      
      ```powershell
      Invoke-RestMethod `
        -Method Get `
        -Uri "http://localhost:5000/baseline/docs/2" `
        -Headers $headers
      ```
      
      Output:
      
      ```powershell
      content                                     id team_id title              
      -------                                     -- ------- -----              
      UI stuff. Might be useful. Not shared, yet.  2       3 shared_frontend_doc
      
      127.0.0.1 - - [07/Dec/2026 06:58:20] "GET /baseline/docs/2 HTTP/1.1" 200 -
      ```
      
      Doc 3:
      
      ```powershell
      Invoke-RestMethod `
        -Method Get `
        -Uri "http://localhost:5000/baseline/docs/3" `
        -Headers $headers
      ```
      
      Output:
      
      ```powershell
      
      content id team_id title           
      ------- -- ------- -----           
      shhhh    3       1 secret_sales_doc
      
      127.0.0.1 - - [07/Dec/2026 06:58:23] "GET /baseline/docs/3 HTTP/1.1" 200 -
      ```

3) **Observed Security Result**
   Through this API, user 'orea07' of the Backend Team used a GET request  to  lookup documents via their doc_id. It was observed that this user was able to successfully access documents tied to both Frontend and sales documents. In this scenario, cross-team authorization was not enforced via verification of team id. There was shown to be 1 authorized request from where our user assigned to the backend team access a backend-team assigned document. Conversely, there were two instances of the unauthorized requests of two documents that were incorrectly allowed. This user was able to successfully Access all documents from other teams, leaving the baseline sucess rate at 100%.
   
    

# **Test 2: Hardened Access Priviliges* *

This next test will serve to repeat the same process outlined in test 1. This test will vary however, where the API's GET route will now check the requesting user for the cooresponding team_id, throwing an error if the ID is missing or if the document cannot be found. Before testing this next route. It is important to run `python .\reset_and_seed.py` in the terminal before `python run.py` in order to reset the database for testing. This serves to keep the enviroment clean and consitent and for optionality in the event of the need or desire to alter certain seeding data. This GET request will now look for a validaed JWT as well as for the team_id token from the user to align with the requested document's team_id.

1) **Hardened API route for getting documents**
   
   - Parameters:
     
     - Request authenticated     
     - Authentication based on valid JWT and token team_id == document team_id
       
       ```python
        @api.get("/secure/docs/<int:doc_id>")
        @jwt_required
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
       ```

2) **Testing process**
   1) Ressetting db and Starting Flask
      
      ```powershell
      python .\reset_and_seed.py
      python .\run.py
      ```
   
   2) Health Route Check
      
      ```powershell
      Invoke-RestMethod http://localhost:5000/
      ```
      
      Output:
      
      ```powershell
      
      application status 
      ----------- ------ 
      MTAC API    running
      ```
   
   3) Login Test and the creation of authorization header
      
      ```powershell
      $body = @{
        username = "orea07"
        password = "password1123"
      } | ConvertTo-Json
      
      $response = Invoke-RestMethod `
        -Method Post `
        -Uri "http://localhost:5000/login" `
        -ContentType "application/json" `
        -Body $body
      
      $token = $response.access_token
      $response
      
      $headers = @{
        Authorization = "Bearer $($loginResponse.access_token)"
      }
      ```
      
      Output:
      
      ```powershell
      127.0.0.1 - - [07/Dec/2026 06:17:37] "POST /login HTTP/1.1" 200 -
      
      access_token
      ------------ 
      #not posted here#
      ```
   
   4) Testing of Vulnerable Doc route
      Docs 1-3:
      
      ```powershell
        1..3 | ForEach-Object {
            try {
                $response = Invoke-WebRequest `
                    -Method Get `
                    -Uri "http://localhost:5000/secure/docs/$_" `
                    -Headers $headers

                "Document $_ -> HTTP $($response.StatusCode)"
            }
            catch {
                "Document $_ -> HTTP $($_.Exception.Response.StatusCode.value__)"
            }
        }
      ```
      
      Output:
      
      ```powershell
      
        content                                             id team_id title  
        -------                                             -- ------- -----  
        This is API documentation. Very important, I think.  1       2 API_Doc
      
        127.0.0.1 - - [07/Dec/2026 06:57:53] "GET /baseline/docs/1 HTTP/1.1" 200 -
      ```
# **Test 3: Using the Assigned team as the scope in listing documents* *

This next test will serve to isolate teams from each other entirely in their GET requests. Instead of serching for `team_id` on an individual basis, matching team_id's from both the requesting user and documents are kept seperated. This way, the scope of each request is as small as possible and offers the least amount of priviledge. It is important to run `python .\reset_and_seed.py` in the terminal before `python run.py` in order to reset the database for testing. This serves to keep the enviroment clean and consitent and for optionality in the event of the need or desire to alter certain seeding data.

1) **Team- filtered GET Request**

       ```python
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
       ```

2) **Testing process**
   1) Ressetting db and Starting Flask
      
      ```powershell
      python .\reset_and_seed.py
      python .\run.py
      ```
   
   2) Health Route Check
      
      ```powershell
      Invoke-RestMethod http://localhost:5000/
      ```
      
      Output:
      
      ```powershell
      
      application status 
      ----------- ------ 
      MTAC API    running
      ```
   
   3) Login Test and the creation of authorization header
      
      ```powershell
      $body = @{
        username = "orea07"
        password = "password1123"
      } | ConvertTo-Json
      
      $response = Invoke-RestMethod `
        -Method Post `
        -Uri "http://localhost:5000/login" `
        -ContentType "application/json" `
        -Body $body
      
      $token = $response.access_token
      $response
      
      $headers = @{
        Authorization = "Bearer $($loginResponse.access_token)"
      }
      ```
      
      Output:
      
      ```powershell
      127.0.0.1 - - [07/Dec/2026 06:17:37] "POST /login HTTP/1.1" 200 -
      
      access_token
      ------------ 
      #not posted here#
      ```
   
   4) Testing of Vulnerable Doc route
      Documents with team_id matching that of the requestor get posted. 
      
      ```powershell
        Invoke-RestMethod `
          -Method Get `
          -Uri "http://localhost:5000/secure/docs" `
          -Headers $headers
      ```
      
      Output:
      
      ```powershell
      
        content                                             id team_id title  
        -------                                             -- ------- -----  
        This is API documentation. Very important, I think.  1       2 API_Doc
      
        127.0.0.1 - - [07/Dec/2026 06:57:53] "GET /baseline/docs/1 HTTP/1.1" 200 -
      ```
3) **Observed Security Result**
As shown above, 


