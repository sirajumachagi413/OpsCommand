# OpsCommand

OpsCommand is a lightweight IT Incident Management System built with Python Flask and SQLite. It provides a simple, efficient way for organizations to track, manage, and resolve IT support tickets.

## Features

-   **Ticket Submission:** Users can easily submit support tickets with details like priority, issue type, and description.
-   **Admin Dashboard:** A real-time dashboard for IT support staff to view all open tickets.
-   **Instant Resolution:** Resolution buttons allow admins to close tickets without full page reloads, using AJAX for a smooth user experience.
-   **Responsive Design:** A clean, modern UI built with CSS and Google Fonts (Inter) that looks great on all devices.
-   **Data Persistence:** Uses SQLite for zero-configuration, reliable data storage.

## Tech Stack

-   **Backend:** Python 3, Flask
-   **Database:** SQLite 3
-   **Frontend:** HTML5, CSS3, JavaScript (ES6+)

## Getting Started

### Prerequisites

-   Python 3.x installed on your system.

### Installation

1.  Clone the repository or download the source code.
2.  Navigate to the project directory:
    ```bash
    cd OpsCommand
    ```
3.  Install the required Python packages (it is recommended to use a virtual environment):
    ```bash
    pip install flask
    ```

### Running the Application

1.  Start the Flask server:
    ```bash
    python app.py
    ```
2.  The application will start, and the database (`tickets.db`) will be automatically initialized if it doesn't exist.
3.  Open your web browser and go to:
    ```
    http://127.0.0.1:5000
    ```

## Usage

1.  **Submit a Ticket:**
    -   Go to the home page.
    -   Fill out the form with your name, email, issue type, priority, and description.
    -   Click "Submit Ticket".
2.  **Manage Tickets (Admin):**
    -   Click "Admin Dashboard" in the navigation bar or go to `/dashboard`.
    -   View the list of all tickets.
    -   Click the "Resolve" button next to a ticket to mark it as complete.

## License

This project is open-source and free to use.
