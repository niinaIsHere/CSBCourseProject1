## Course Project 1

This repository is for the Cyber Security Base course's Course Project 1.

### Thought Catalogue App

Users can post 'thoughts' to the 'wall' of the app.  
It's possible to protect your thought by requiring a PIN to unlock it.  
Users are able to also delete their own thought postings.  
Registering a user, logging in and logging out are all enabled.  

Inside the application, the 'thought posts' are referred to as 'notes' for convenience.  
Notes are only referred to as thoughts when references are visible to users.

### Flaws
This app includes five deliberately added security flaws:

1. Broken Access Control
2. Cryptographic Failures
3. Injection
4. Identification and Authentication Failures
5. Security Logging and Monitoring Failures

### Installing and running the app
1. clone the repository
```bash
git clone https://github.com/niinaIsHere/CSBCourseProject1.git
```
3. Move inside repository folder
```bash
cd CSBCourseProject1
```
4. Create virtual environment and activate it  
Linux and Mac:  
```bash
python3 -m venv venv
source venv/bin/activate
```
Windows:  
```bash
python -m venv venv
venv\Scripts\activate
```
5. Install requirements
```bash
pip install -r requirements.txt
```
6. Run database migrations
```bash
python manage.py migrate
```
7. Start app
```bash
python manage.py runserver
```
