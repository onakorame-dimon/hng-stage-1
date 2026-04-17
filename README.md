# HNG DEVOPS STAGE 1 PROJECT


## Project Description

Creating an API endpont using FastAPI.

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

Client on the Web ==> Nginx server ==> Univcorn server ==> FastAPI 

The Nginx server, Univcorn server runs on an Ubuntu VM hosted in the cloud. 


## Prequisites to run this project
There are perequisite software necessary to run this program.

You can use your systems package manager to install them.

- Python3 
- Nginx
- Fast API

## Running the Project locally 

```bash
# Clone the repository
git clone https://github.com/onakorame-dimon/hng-stage-1.git

# Ensure you are in the repository directory 
pwd 

#Configuring the virtual environment

#Create a directory and cd into the directory 
mkdir hng-devops
cd hng-devops 

#Next, create a virtual environment using the command
python3 -m venv .venv

# Activate the virtual environment
Source .venv/bin/activate

#Install the FAST API 
pip install fastapi[standard] *

# Configure the application

#Copy the file main.py in the repository directory to the virtual environment directory

cp main.py hng-devops/main.py

# Configure the univcorn server as a systemd service. 

# Create the configuration file 
Sudo nano /etc/systemd/system/fastapi.service 


# Copy the contents of the configuration file fastapi.config   to the file and save it. 

# NOTE: Ensure you replace [username] with the appropriate username. Also, remember to remove the "[]" 

# Start the service using systemctl
sudo systemctl start fastapi.service 

# Configure Nginx

# Replace the contents of the file /etc/nginx/sites-available/default with what is in the nginx.conf file

# Reload Nginx

sudo nginx -s reload 
```

## Testing the api

Use curl to run the below commands to test the api

```bash
curl [ip-address of server/localhost if running locally]:80 
```

This should return the message:

{"message": "The API is running"}