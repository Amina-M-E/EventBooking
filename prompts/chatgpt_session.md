
Loading older messages…
Event Ticket Booking System
A full-stack web application for managing events and booking tickets. The system provides separate functionality for regular users and administrators, including event management, ticket booking, booking cancellation, and seat management.

1. Project Overview
The Event Ticket Booking System allows users to register, log in, browse upcoming events, book tickets, and manage their bookings.


Administrators can create, update, and delete events, as well as increase or reduce available seats.


The application uses a Django REST Framework backend and a React frontend.

2. Technology Stack
Component	Technologies
Frontend	React.js, Vite, Tailwind CSS
Backend	Python, Django, Django REST Framework
Database	SQLite
Authentication	JWT (Simple JWT)
API Communication	Fetch API / REST
Version Control	Git and GitHub
3. Features
User Features
User registration and login.
JWT-based authentication.
View upcoming events.
Search and filter events.
View event information and ticket prices.
Book tickets.
View personal bookings.
Cancel eligible bookings.
Administrator Features
Administrator authentication.
Create new events.
View and manage events.
Update event information.
Delete events.
Add available seats.
Reduce available seats.
Booking and Validation
Unique event codes.
Ticket quantity validation.
Availability validation before booking.
Prevention of bookings for past events.
Storage of booking price and total price.
Prevention of duplicate cancellation.
Booking ownership validation.
Restoration of available seats after successful cancellation.
4. Project Structure
EventTicketBooking/
│
├── backend/
│   ├── api/
│   │   ├── migrations/
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   └── tests/
│   │
│   ├── config/
│   └── manage.py
│
├── frontend/
│   ├── src/
│   │   ├── Components/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── App.jsx
│   │   └── main.jsx
│   └── package.json
│
├── docs/
│   └── screenshots/
│
├── prompts/
│
└── README.md
5. Installation and Setup
Prerequisites
Python
Node.js and npm
Git
Backend Setup
Open a terminal and navigate to the backend directory:

cd backend
Create and activate a virtual environment:

python -m venv venv
Windows PowerShell:

.\venv\Scripts\Activate.ps1
Install the required packages:

pip install django djangorestframework django-cors-headers djangorestframework-simplejwt pytest pytest-django
Apply database migrations:

python manage.py makemigrations
python manage.py migrate
Create an administrator account:

python manage.py createsuperuser
Start the backend server:

python manage.py runserver
Backend development server:


http://127.0.0.1:8000/

Frontend Setup
Open another terminal:

cd frontend
Install dependencies:

npm install
Start the frontend development server:

npm run dev
Frontend development server:


http://localhost:5173/

6. API Endpoints
Authentication
Method	Endpoint	Description
POST	/api/auth/register/	Register a user
POST	/api/auth/login/	Obtain JWT tokens
POST	/api/auth/refresh/	Refresh access token
GET	/api/auth/me/	Get authenticated user details
Events
Method	Endpoint	Description
GET	/api/events/	List events
POST	/api/events/	Create an event (Admin)
GET	/api/events/search/	Search and filter events
GET	/api/events/<id>/	Retrieve event details
PUT	/api/events/<id>/	Update an event (Admin)
DELETE	/api/events/<id>/	Delete an event (Admin)
POST	/api/events/<id>/add-seats/	Add available seats (Admin)
POST	/api/events/<id>/reduce-seats/	Reduce available seats (Admin)
Bookings
Method	Endpoint	Description
POST	/api/events/<id>/book/	Book tickets
GET	/api/bookings/me/	View personal bookings
POST	/api/bookings/<id>/cancel/	Cancel a booking
Protected Test Endpoint
Method	Endpoint	Description
GET	/api/test/protected/	Test authenticated access
7. Testing
The backend uses automated tests to verify application functionality and validation rules.


Run the backend test suite:

cd backend
python manage.py test
Frontend production build:

cd frontend
npm run build
Test Results: Add the actual backend test count and results after running the final test suite.

8. Application Screenshots
Screenshots demonstrating the application are available in docs/screenshots/.

Login Page

Registration Page

User Dashboard

Ticket Booking

My Bookings

Administrator Dashboard

9. AI Usage Disclosure
AI tools were used as development assistance during this project.


Tool Used: ChatGPT


AI assistance was used for:

Understanding Django and Django REST Framework concepts.
Discussing backend architecture and API implementation.
Identifying and debugging programming errors.
Understanding React components and frontend integration.
Developing and reviewing validation logic.
Understanding test cases and edge cases.
Improving project documentation.
The AI tool was used as an assistant during development. The implementation, integration, execution, and verification of the application were carried out as part of the project development process.

Reflection
Working on this project helped me understand how a React frontend communicates with a Django REST API. I gained practical experience with authentication, database operations, API development, booking logic, validation, and testing.


I also learned the importance of handling edge cases, maintaining data consistency, debugging errors, and testing application functionality before submission.

10. Future Enhancements
Online payment gateway integration.
Email confirmation for successful bookings.
QR-code-based digital tickets.
Deployment to a production server.
Improved administrative analytics.
11. Author
Project: Event Ticket Booking System


Purpose: Academic / Technical Assessment Project

is the author correct?also where should i create read.md in mainfolder walong front end and backend?

Yes! Your README structure is good. Just make two small changes before submitting.

1. Where should README.md be created?
Create it in the main project folder, at the same level as backend and frontend.

Your structure should look like this:

EventTicketBooking/
│
├── backend/
│   ├── api/
│   ├── config/
│   └── manage.py
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
├── docs/
│   └── screenshots/
│
├── prompts/
│
└── README.md   ← CREATE IT HERE
In VS Code:

Right-click the main EventTicketBooking folder.

Select New File.

Name it README.md.

Paste your documentation.

Save with Ctrl + S.

Do not create it inside backend or frontend.

2. Is the Author section correct?
Your current section says:

Project: Event Ticket Booking System
Purpose: Academic / Technical Assessment Project

This is acceptable, but it isn't really an author section because it doesn't identify the author.

I recommend:

11. Author
Project: Event Ticket Booking System

Developed by: Amina M. E.

Course: Master of Computer Applications (MCA)

Institution: Sree Narayana Gurukulam College of Engineering

Purpose: Academic / Technical Assessment Project

Use your preferred name and official details as they should appear in your submission.

3. Two final README improvements
Under Test Results, replace the placeholder with your actual backend test result. Don't claim a pass unless you ran the tests.

Under Application Screenshots, insert the screenshots using Markdown, for example:

### Administrator Dashboard

![Admin Dashboard](docs/screenshots/admin-dashboard.png)
Your screenshot of the admin page is suitable.

One final reminder: Keep your complete ChatGPT conversation export in the prompts/ folder if that is required by your assessment.

You're very close to finishing! ❤️

can i edit readme later?
Absolutely! ❤️ You can edit README.md anytime, even after committing or submitting your project (unless your submission portal has locked it).

For example, you can later:

Add more screenshots.

Update backend test results.

Correct the author details.

Improve installation instructions.

Add new features or API endpoints.

If you've already committed it, save your changes and run:

git add README.md
git commit -m "Update project documentation"

If you've already pushed to GitHub, push the new commit too:

git push

My advice: Save a basic README now so your project is documented before the deadline. You can polish it later.

