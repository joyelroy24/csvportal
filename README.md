# User CSV Import API

A Django REST Framework API that imports user data from a CSV file
(`name`, `email`, `age`) with **server-side validations**.


## Requirements
- Python 3.10+
- Django 4.x
- Django REST Framework

---

## Installation & Setup

```bash
# 1️ Clone repository
git clone https://github.com/joyelroy24/csvportal.git
cd csvportal

# 2️ Create virtual environment
python -m venv venv
source venv/bin/activate    # Linux/Mac
venv\Scripts\activate       # Windows

# 3️ Install dependencies
pip install -r requirements.txt

# 4️ Run migrations
python manage.py migrate

# 5️ Start development server
python manage.py runserver
