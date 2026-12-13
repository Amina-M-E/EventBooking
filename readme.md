# Event Ticket Booking System

A full-stack web application for managing events and booking tickets. The system provides separate functionality for regular users and administrators, including event management, ticket booking, booking cancellation, and seat management.

## 1. Project Overview

The Event Ticket Booking System allows users to register, log in, browse upcoming events, book tickets, and manage their bookings.

Administrators can create, update, and delete events, as well as increase or reduce available seats.

The application uses a Django REST Framework backend and a React frontend.

## 2. Technology Stack

| Component | Technologies |
|---|---|
| Frontend | React.js, Vite, Tailwind CSS |
| Backend | Python, Django, Django REST Framework |
| Database | SQLite |
| Authentication | JWT (Simple JWT) |
| API Communication | Fetch API / REST |
| Version Control | Git and GitHub |

## 3. Features

### User Features
- User registration and login.
- JWT-based authentication.
- View upcoming events.
- Search and filter events.
- View event information and ticket prices.
- Book tickets.
- View personal bookings.
- Cancel eligible bookings.

### Administrator Features
- Administrator authentication.
- Create new events.
- View and manage events.
- Update event information.
- Delete events.
- Add available seats.
- Reduce available seats.

### Booking and Validation
- Unique event codes.
- Ticket quantity validation.
- Availability validation before booking.
- Prevention of bookings for past events.
- Storage of booking price and total price.
- Prevention of duplicate cancellation.
- Booking ownership validation.
- Restoration of available seats after successful cancellation.

## 4. Project Structure

```text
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
```

## 5. Installation and Setup

### Prerequisites
- Python
- Node.js and npm
- Git

### Backend Setup

Open a terminal and navigate to the backend directory:

```bash
cd backend
```

Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install the required packages:

```bash
pip install django djangorestframework django-cors-headers djangorestframework-simplejwt pytest pytest-django
```

Apply database migrations:

```bash
python manage.py makemigrations
python manage.py migrate
```

Create an administrator account:

```bash
python manage.py createsuperuser
```

Start the backend server:

```bash
python manage.py runserver
```

Backend development server:

`http://127.0.0.1:8000/`

### Frontend Setup

Open another terminal:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the frontend development server:

```bash
npm run dev
```

Frontend development server:

`http://localhost:5173/`

## 6. API Endpoints

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/auth/register/` | Register a user |
| POST | `/api/auth/login/` | Obtain JWT tokens |
| POST | `/api/auth/refresh/` | Refresh access token |
| GET | `/api/auth/me/` | Get authenticated user details |

### Events

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/events/` | List events |
| POST | `/api/events/` | Create an event (Admin) |
| GET | `/api/events/search/` | Search and filter events |
| GET | `/api/events/<id>/` | Retrieve event details |
| PUT | `/api/events/<id>/` | Update an event (Admin) |
| DELETE | `/api/events/<id>/` | Delete an event (Admin) |
| POST | `/api/events/<id>/add-seats/` | Add available seats (Admin) |
| POST | `/api/events/<id>/reduce-seats/` | Reduce available seats (Admin) |

### Bookings

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/events/<id>/book/` | Book tickets |
| GET | `/api/bookings/me/` | View personal bookings |
| POST | `/api/bookings/<id>/cancel/` | Cancel a booking |

### Protected Test Endpoint

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/test/protected/` | Test authenticated access |

## 7. Testing

The backend uses automated tests to verify application functionality and validation rules.

Run the backend test suite:

```bash
cd backend
python manage.py test
```

Frontend production build:

```bash
cd frontend
npm run build
```

**Test Results:** Add the actual backend test count and results after running the final test suite.

## 8. Application Screenshots

Screenshots demonstrating the application are available in `docs/screenshots/`.

### Login Page

![Login Page](docs/screenshots/login.png)

![alt text](image.png)
### Registration Page

![Registration Page](docs/screenshots/register.png)

### User Dashboard

![User Dashboard](docs/screenshots/user-dashboard.png)

### Ticket Booking

![Booking Page](docs/screenshots/booking.png)

### My Bookings

![My Bookings](docs/screenshots/my-bookings.png)

### Administrator Dashboard

![Admin Dashboard](docs/screenshots/admin-dashboard.png)

## 9. AI Usage Disclosure

AI tools were used as development assistance during this project.

**Tool Used:** ChatGPT

AI assistance was used for:
- Understanding Django and Django REST Framework concepts.
- Discussing backend architecture and API implementation.
- Identifying and debugging programming errors.
- Understanding React components and frontend integration.
- Developing and reviewing validation logic.
- Understanding test cases and edge cases.
- Improving project documentation.

The AI tool was used as an assistant during development. The implementation, integration, execution, and verification of the application were carried out as part of the project development process.

### Reflection

Working on this project helped me understand how a React frontend communicates with a Django REST API. I gained practical experience with authentication, database operations, API development, booking logic, validation, and testing.

I also learned the importance of handling edge cases, maintaining data consistency, debugging errors, and testing application functionality before submission.

## 10. Future Enhancements

- Online payment gateway integration.
- Email confirmation for successful bookings.
- QR-code-based digital tickets.
- Deployment to a production server.
- Improved administrative analytics.

## 11. Author

**Project:** Event Ticket Booking System

**Developed by:** Amina M. E.

**Co Author :** Chat gpt 