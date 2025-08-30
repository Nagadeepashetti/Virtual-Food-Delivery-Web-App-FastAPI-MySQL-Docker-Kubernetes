# 🍔 Virtual Food Delivery Web Application  

This project is a Virtual Food Delivery Web Application built with FastAPI. It simulates a modern online food delivery system with microservices, database integration, authentication, and containerization.

 Features
1.FastAPI Backend – Lightweight and high-performance REST API framework.
2.Orders Microservice – Handles food orders efficiently.
3.MySQL Integration – Persistent database for storing orders and user data.
4.Pydantic Models – Data validation and request/response schemas.
5.Authentication – Secured with Basic Authentication.
6.API Testing – Fully tested with Swagger UI and Postman.
7.Containerization – Dockerized and deployed with Kubernetes.
8.Version Control – Managed with Git and GitHub.

🛠️ Tech Stack
Language: Python 3.13
Framework: FastAPI
Database: MySQL
Tools: Docker, Kubernetes
Testing: Swagger UI, Postman
Version Control: Git & GitHub

Clone the Repository
git clone https://github.com/Nagadeepashetti/rtual-Food-Delivery-Web-App-FastAPI-MySQL-Docker-Kubernetes/upload

cd virtual-food-delivery

Create Virtual Environment
python -m venv venv
source venv/bin/activate   # On macOS/Linux
venv\Scripts\activate      # On Windows

Install all the deopendencies
pip install fastapi
pip install pymysql
pip install uvicorn

Run the Application
uvicorn orders.main:app --reload

📖 API Documentation
Swagger UI: http://127.0.0.1:8000/docs
ReDoc: http://127.0.0.1:8000/redoc
