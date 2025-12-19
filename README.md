"# shool_management"
The line below installs the packages listed in this requirements file
#pip install -r requirements.txt
Run the development server
#python manage.py runserver

You should see:
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.

Create initial database (SQLite for development)
#python manage.py migrate

Create admin account
#python manage.py createsuperuser

# Make sure your virtual environment is activated!

Create migration files
#python manage.py makemigrations

# You should see:

# Migrations for 'equipment':

# equipment/migrations/0001_initial.py

# - Create model Equipment

# Migrations for 'rooms':

# rooms/migrations/0001_initial.py

# - Create model Room

# - Create model RoomAvailability

# ... etc

Apply migrations to database
#python manage.py migrate

# You should see:

# Running migrations:

# Applying equipment.0001_initial... OK

# Applying rooms.0001_initial... OK

# ... etc
