# Multi-Port Nginx Server and Automated Testing Suite

This project implements a web server environment managed via Docker Compose.

## Features
* Multi port Configuration: Nginx is configured to listen on ports 8080 (http), 8081 (Custom Response) and 443 (https).
* Rate Limiting: Implementation of request throttling to prevent abuse, returning a 429 Too Many Requests status code when limits are exceeded.
* SSL: Secure traffic handling on port 443 using self signed certificates.
* Automated Validation: A Python testing script that verifies status codes and validates the rate limiting.
* CI/CD: A GitHub Actions workflow that builds the environment and runs the tests on every push.

## Project Structure
* nginx/: Contains the Dockerfile and Nginx configuration files.
* tester/: Contains the Python test script and its Dockerfile.
* docker-compose.yml: Orchestrates the communication between the web server and the tester.

## Service Endpoints
* Port 8080: Serves static HTML content.
* Port 8081: Configured to return a 418  status code for routing validation.
* Port 443: Secure endpoint returning a success message over https.

## How to Run
1. Ensure Docker Desktop is running on your machine.
2. Clone this repository.
3. Run the following command in the root directory:
   ```bash
   docker compose up --build