# CRM System (Django)
This is a simple CRM system built with Django.
It provides full CRUD functionality for Clients, Deals, and Notes, including an admin-based interface and REST API endpoints.


## How to run the project
- Install dependencies

`cd crm`

`python -m venv .venv`

`pip install -r requirements.txt`

- Database Setup. Apply migrations

`python manage.py makemigrations`

`python manage.py migrate`

- Create a Superuser (for Django Admin)

`python manage.py createsuperuser`

- Run the Server
`python manage.py runserver`

The application will be available at:
1. Admin Panel: `http://127.0.0.1:8000/admin/`
2. API endpoints: `http://127.0.0.1:8000/api/`

- Run Tests

`python manage.py test`


## Features Implemented
###  Clients
1. Full CRUD operations
2. Client list with:
    - Pagination
    - Search by name, email, or phone (case-insensitive, substring search)
3. Client detail view:
    - displays all related deals
4. Admin enhancements:
    - Search in admin by name, email, phone
    - Button “Create a deal”
    - Button “Show deals”

### Deals
1. Full CRUD operations
2. Fields:
    - Client (ForeignKey)
    - Title
    - Amount
    - Status (new, in_progress, won, lost)
3. Admin enhancements:
    - Filter by status
    - Filter by client name
    - Button “Notes” (shows all notes for the deal)
    - Button “Add note”
    - Button “Add deal” (pre-filled with the same client)

### Notes
1. Full CRUD operations
2. Notes are linked to deals
3. Admin view shows:
    - Deal title
    - Note text
    - Creation date


## API Endpoints
- Returns a list of all clients in JSON format.

`GET /api/clients/`

- Returns all deals filtered by status.

`GET /api/deals/?status=new`


## Chosen Approach
Selected Approach: Django Admin–based CRM
For this project, the Django Admin–based approach was chosen as the primary way to build the CRM system.

### Why this approach was selected
The main goal of the project was to quickly deliver a fully functional CRM with complete CRUD functionality, relational navigation, and filtering capabilities.  Django Admin provides these features out of the box, which makes it the most efficient solution for this scope.

### Key reasons:
1. Fast development
    - Full CRUD for Clients, Deals, and Notes without writing custom pages
2. Built-in features
    - Authentication and permissions
    - Filtering, searching, pagination
    - Foreign key navigation
3. Minimal code, maximum functionality
    - Advanced CRM flows implemented via admin customization (buttons, filters, pre-filled forms)
4. Ideal for MVP and test assignments
    - Focus on data model and logic instead of UI boilerplate

### What was implemented using Django Admin
1. Full CRUD for:
    - Clients
    - Deals
    - Notes
2. Advanced admin customizations:
    - Search by name, email, phone
    - Filters by status and client
    - Context-aware buttons:
        Create deal
        Show deals
        Add deal
        Notes
        Add note
3. Seamless navigation between related entities: Client → Deals → Notes
