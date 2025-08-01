# GigFlow

GigFlow is a lightweight backend platform designed to help gig workers **aggregate their income data** and **optimize tax reporting**.  
This take-home project simulates a real-world integration challenge using two APIs:

- [Argyle](https://docs.argyle.com/) — for gig income and paystub data  
- [Column Tax](https://www.columntax.com/) — for tax refund estimation (not included in this demo)

---

##  Features

- Fetch paystub data for a given user and month  
- Aggregate gross/net income by employer  
- Calculate total income and net pay percentage per employer  
- Secure integration with Argyle API using Basic Auth

---

##  Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/yourname/gigflow.git
cd gigflow
```
###  2. Create virtual environment and install dependencies
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```
### 3. Set environment variables
Before running the app, you need to set your Argyle sandbox credentials:
```Bash
export ARGYLE_USER="your_argyle_username"
export ARGYLE_PASSWORD="your_argyle_password"
```
### 4. Run the application
```Bash
python app.py
```
By default the app will be available at:
 http://localhost:5000

##  API Endpoints
POST /argyle/link-token  
Description:Fetches a link token for the specified user from the Argyle API.  

Request Body:
```bash
{
  "id": "USER_ID"
}
```
Response: Argyle's raw token response.

GET /argyle/user-income 

Description:
Aggregates paystub data for a specific user and month, grouped by employer. Calculates total gross/net pay and each employer's percentage contribution to net pay.

Query Parameters:
+ id (string): Argyle user ID (required)
+ year (int): Year in YYYY format (required)
+ month (int): Month as integer (1–12) (required)  

Response:
```Bash
{
  "total_net_pay": 500.0,
  "by_employer": {
    "DoorDash": {
      "gross_pay": 200.0,
      "net_pay": 200.0,
      "net_pay_percentage": 40.0
    },
    "goPuff": {
      "gross_pay": 300.0,
      "net_pay": 300.0,
      "net_pay_percentage": 60.0
    }
  }
}
```

