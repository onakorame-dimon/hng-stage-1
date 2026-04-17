<img width="989" height="111" alt="image" src="https://github.com/user-attachments/assets/968577b0-2dbb-49d1-b83d-d19992c096e8" /># hng-stage-1
HNG Stage 1 Project

## Project Description

An API endpoint created using FastAPI.
The API has three endpoints:

GET / : returns the following JSON response exactly:
{
  "message": "API is running"
}

GET /health : returns the following JSON response exactly:
{
  "message": "healthy"
}
GET /me : returns the following JSON response exactly:

{
  "name": "Dimon Onakorame",
  "email": "dimonjerry@gmail.com",
  "github": " https://github.com/dimon-onakorame"
}

## Project Architecture
Architecture 
Client on the Web ==> Nginx server ==> Univcorn server ==> FastAPI 
The Nginx server, Univcorn server runs on a Ubuntu VM hosted in the cloud. 


## Prequisites to run this project
There are perquisite software necessary to run this program. 
You can use your systems package manager to install them.
Python3 
Nginx
Fast API

Clone this repository 
Copy the contents of the 
Git clone : git url 

Configuring the virtual environment
Create a directory and cd into the directory 

Next, create a virtual environment using the command

Python3 -m venv .venv

Activate the virtual environment
Source .venv/bin/activate

Install the FAST API 
use the command 
pip install fastapi[standard] *

Configure the application

Copy the file named main.py to the virtual environment directory

Configure the univcorn server as a systemd service. 

Create the configuration file 

Sudo nano /etc/systemd/system/fastapi.service 

Copy the contents of the configuration file in fastapi.config   to the file and save it. 
Ensure you change necessary parameters to match the configuration of your device. 

Start the service using systemctl
Sudo systemctl 

