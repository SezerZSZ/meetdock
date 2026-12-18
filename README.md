# MeetHub — Smart Workspace & Meeting Room Finder

**MeetHub** is a full-stack Django web application for corporate and co-working organizations to manage office hubs, search equipped meeting rooms, schedule conflict-free reservations, and track room maintenance tickets.

- **Live Deployed Application:** `https://meetdock.onrender.com/`
- **Public GitHub Repository:** `https://github.com/SezerZSZ/meetdock`

---

## Key Features

- **Custom Authentication & Employee Profiles:** Extended user model (`AppUser`) paired with a 1-to-1 `EmployeeProfile` automatically provisioned via Django signals, supporting avatar uploads and read-only email protection.
- **Office Hubs & Meeting Room Catalog:** Browse buildings and filter rooms by office hub and minimum seat capacity, complete with amenity badges, hourly rates, and photo uploads.
- **Conflict-Free Room Reservations:** Custom model and form validations prevent past-date bookings, weekend bookings, inactive room bookings, and overlapping time-slot collisions.
- **Maintenance Incident Reporting:** Users can report faulty equipment on specific meeting rooms with priority levels (`LOW`, `MEDIUM`, `HIGH`) and resolution tracking.
- **Role-Based Access Control:** Custom `OwnerOrStaffRequiredMixin` restricts edit/delete actions to resource creators or staff, complemented by two configured Django Admin groups (`Facility Managers` and `Support Coordinators`).
- **RESTful API (Django REST Framework):** Public room discovery endpoints and authenticated personal reservation endpoints.
- **Asynchronous Notifications (`asyncio`):** Non-blocking `asyncio` email confirmation dispatch triggered automatically upon creating a room reservation.

---

## Architecture (5 Apps & 6 Models)

| App | Responsibility | Database Models |
| :--- | :--- | :--- |
| **`accounts`** | Authentication, custom user model, and employee profiles | `AppUser` (`AbstractUser`), `EmployeeProfile` (`OneToOneField`) |
| **`spaces`** | Office buildings, room amenities, and meeting room inventory | `OfficeHub`, `Amenity`, `MeetingRoom` |
| **`bookings`** | Time-slot reservations, conflict validation, and async confirmations | `Reservation` |
| **`incidents`** | Room equipment issue reports and resolution tracking | `MaintenanceTicket` |
| **`api`** | Django REST Framework serializers, views, and permissions | *(Exposes `MeetingRoom` and `Reservation` endpoints)* |

### Database Relationships
- **One-to-One:** `AppUser` ↔ `EmployeeProfile`
- **Many-to-One (`ForeignKey`):** `OfficeHub` → `MeetingRoom`, `AppUser` → `MeetingRoom`, `MeetingRoom` → `Reservation`, `AppUser` → `Reservation`, `MeetingRoom` → `MaintenanceTicket`, `AppUser` → `MaintenanceTicket`
- **Many-to-Many (`ManyToManyField`):** `MeetingRoom` ↔ `Amenity`, `Reservation` ↔ `AppUser` (`attendees`)

---

## REST API Endpoints

| Method | Endpoint | Access | Description |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/rooms/` | Public (`AllowAny`) | Lists all active meeting rooms with hub name and amenities |
| `GET` | `/api/rooms/<int:pk>/` | Public (`AllowAny`) | Retrieves detailed information for a single meeting room |
| `GET` / `POST` | `/api/reservations/` | Authenticated (`IsAuthenticated`) | Lists current user's reservations or creates a new booking |

---

## Local Setup & Installation

1. **Clone the repository and navigate to the Django project root:**
 ```bash
 git clone https://github.com
 cd meetdock/meetdock
 ```

2. **Create and activate a virtual environment:**
 ```bash
 python -m venv .venv
 # Windows:
 .venv\Scripts\activate
 # macOS / Linux:
 source .venv/bin/activate
 ```

3. **Install dependencies:**
 ```bash
 pip install -r requirements.txt
 ```

4. **Configure environment variables:**
 Copy `.env.example` to `.env` and fill in your PostgreSQL credentials and `SECRET_KEY`:
 ```bash
 cp .env.example .env
 ```

5. **Run database migrations and create an admin user:**
 ```bash
 python manage.py migrate
 python manage.py createsuperuser
 ```

6. **Start the development server:**
 ```bash
 python manage.py runserver
 ```

7. **Run the automated test suite (22 tests):**
 ```bash
 python manage.py test
 ```