"""
Python for web development
"""

"""
web development means
- Developing websites
- Developing REST-API
- Developing Microservices
"""

"""
In python, we have many web frameworks for web development. 
which we can use to 
- Developing websites
- Developing REST-API
- Developing Microservices
"""

"""
Few popular python web framework names are:

flask framework 
    # Small framework
    # https://pypi.org/project/Flask/

django framework 
    # Bigger framework, 
    # which implements MVT architecture
    # MVT: Model View Template
    # https://pypi.org/project/Django/
    
fastapi framework 
    # Small framework
    # https://pypi.org/project/fastapi/

Many more
"""

"""
Using below frameworks, we can develop

flask framework: We can develop below 3 things 
    - Developing websites
    - Developing REST-API
    - Developing Microservices

django framework: We can develop below 3 things 
    - Developing websites
    - Developing REST-API
    - Developing Microservices 

fastapi framework: We can develop below 3 things 
    - Developing REST-API
    - Developing Microservices
"""

"""
In this section, we are discussing 
How to use flask framework to develop REST-API
"""

"""
Example to understand term API/REST-API

Suppose, if we want to provide access to our database
with others/public
then
how we can provide access to our database
with others/public?
"""

"""
We have ONE option, that is we can create
separate credentials like username, password etc
with restricted permissions, and we can share

This OPTION is very much limited to within company, project etc
NOT good/made for providing access to our database
with others/public 
"""

"""
We got 2 solutions,

1. SOAP: Simple Object Access Protocol
2. REST: REpresentational State Transfer

Both are called architectures/styles/designs

Both tells how we can provide access to our application with others/public

Both tells to provide/introduce one MAIN-DOOR to our application
    Let everybody enters through MAIN-DOOR. This MAIN-DOOR is
    called INTERFACE. This MAIN-DOOR/INTERFACE is for our
    application. So full name will be
    Application Programming Interface(API)

Both tells how to implement such interfaces

REST came after SOAP

REST is popular

REST is easy to implement

flask, django, fast-api and many other frameworks are already implemented
REST architecture. We just  need to know, how to use flask/fastapi/django
framework to develop REST-API
"""

"""
Assume, We are planning to develop rest-api to provide 
complete-access/full-access to our database
"""

"""
What is the meaning of complete-access/full-access ?
"""

"""
complete-access/full-access mean

Providing access to CREATE new record in our database
Providing access to READ all the records from our database
Providing access to UPDATE all the records from our database
Providing access to DELETE all the records from our database
"""

"""
HTTP Standards
    - We have many http worldwide standards
    - We need to follow http worldwide standards for
        providing complete-access/full-access. something
        like HTTP methods we need to specify
"""

"""
HTTP Methods, we need to specify to provide complete-access/full-access

POST:         Providing access to CREATE new record in our database
GET:          Providing access to READ all the records from our database
PUT:          Providing access to UPDATE entire row in our database
PATCH:       Providing access to UPDATE partially, like update only 'email', only 'address'
DELETE:     Providing access to DELETE all the records from our database
"""

"""
web server:
    - Any web application will run inside webserver only
    - server, which means, it will be having IP and port number
    - IP:port will be the URL to access that server
"""

"""
web server in flask:
    - flask is having builtin web server
    - This builtin web server is very small
    - This builtin web server, we can use only for development
    - This builtin web server, we can't use it for production deployment
    - Few production servers are
        https://wsgi.readthedocs.io/en/latest/servers.html
"""

"""
Below APIs are developed. Use below URLS to access each API

API-1 URL:
    http://127.0.0.1:5000/getdbdata
    
API-2 URL:
    http://127.0.0.1:5000/getwebscrapingdbdata

API-3 URL:
    http://127.0.0.1:5000/getwebscrapingjsondata
"""

# ---------------
# Create App
##############
import flask
my_rest_api_app = flask.Flask("MyRestAPI")
############################

# ---------------
# END POINT - 1:
#   Planned URL: http://127.0.0.1:5000/getdbdata
#   Internally mapped to route: route("/getdbdata")
##############
@my_rest_api_app.route("/getdbdata", methods=["GET"])
def getdbdata():
    import sqlite3
    my_db_connection = sqlite3.connect("mydb.sqlite3")
    my_db_cursor = my_db_connection.cursor()
    my_db_cursor.execute("SELECT * FROM mytable")
    my_db_result = my_db_cursor.fetchall()
    my_db_connection.close()
    return flask.jsonify(my_db_result)
############################

# ---------------
# END POINT - 2:
#   Planned URL: http://127.0.0.1:5000/getwebscrapingdbdata
#   Internally mapped to route: route("/getwebscrapingdbdata")
##############
@my_rest_api_app.route("/getwebscrapingdbdata", methods=["GET"])
def getwebscrapingdata():
    import sqlite3
    my_db_connection = sqlite3.connect("mydb.sqlite3")
    my_db_cursor = my_db_connection.cursor()
    my_db_cursor.execute("SELECT * FROM web_scraping_data_table")
    my_db_result = my_db_cursor.fetchall()
    my_db_connection.close()
    return flask.jsonify(my_db_result)
############################

# ---------------
# END POINT - 3:
#   Planned URL: http://127.0.0.1:5000/getwebscrapingjsondata
#   Internally mapped to route: route("/getwebscrapingjsondata")
##############
@my_rest_api_app.route("/getwebscrapingjsondata", methods=["GET"])
def getwebscrapingjsondata():
    my_json_file_handle = open(file="web_scraping_report.json", mode="r")

    import json
    json_data = json.load(my_json_file_handle)

    my_json_file_handle.close()
    return flask.jsonify(json_data)
############################

# ---------------
# Run server
##############
my_rest_api_app.run() # default host=127.0.0.1 port=5000
# WE can change like
# my_rest_api_app.run(host="", port=)
############################
