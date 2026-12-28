from flask import Flask

app=Flask(__name__)

employees=[
    {
    "id": 1,
    "name": "John Doe",
    "city": "New York",
    "department": "Engineering"
},
{
    "id": 2,
    "name": "Jane Smith",
    "city": "Los Angeles",
    "department": "Marketing"
},
{
    "id": 3,
    "name": "Mike Johnson", 
    "city": "Chicago",
    "department": "Sales"
},
]


@app.get("/")
def home():
    return {
        "message": "Welcome to Emp Management API",
        "application": "Emp Management API",
        "version": "1.0.0"
    }
@app.get("/employees")
def get_employees():
    
    return {
        "data": employees
    }
@app.get("/employees/<int:id>")
def get_employee(id):
    for employee in employees:
        if employee["id"]==id:
            return {
                "data": employee
            }
    return {
        "message": "Employee not found"
    }, 404

if __name__=="__main__":
    app.run(debug=True)