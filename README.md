# Django E-Commerce Product Management

A Django web application for managing products with categories, images, and detailed information.

## Features

- Product model with name, category, price, description, and image
- Category model with ForeignKey relationship
- Admin panel for managing products and categories
- Product listing page
- Product detail page
- Add product form
- Image upload support with Pillow

## Setup Instructions

### 1. Install Python
Make sure Python 3.8+ is installed on your system. Download from [python.org](https://www.python.org/downloads/)

### 2. Create Virtual Environment
```bash
python -m venv venv
```

### 3. Activate Virtual Environment
**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create Superuser (for admin access)
```bash
python manage.py createsuperuser
```
Follow the prompts to create an admin account.

### 7. Run Development Server
```bash
python manage.py runserver
```

The application will be available at: http://127.0.0.1:8000/

## Usage

### Admin Panel
Access the admin panel at: http://127.0.0.1:8000/admin/
- Login with your superuser credentials
- Add categories first
- Then add products

### Product Pages
- **Product List:** http://127.0.0.1:8000/
- **Add Product:** http://127.0.0.1:8000/add/
- **Product Detail:** Click on any product to view details

## Project Structure

```
django_ec_project/
├── ecommerce_project/      # Main project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── products/               # Products app
│   ├── models.py          # Product and Category models
│   ├── views.py           # View functions
│   ├── forms.py           # Product form
│   ├── admin.py           # Admin configuration
│   └── urls.py            # URL patterns
├── templates/             # HTML templates
│   ├── base.html
│   └── products/
│       ├── product_list.html
│       ├── product_detail.html
│       └── add_product.html
├── media/                 # Uploaded images
├── manage.py
└── requirements.txt
```

## Models

### Category
- name (CharField)
- description (TextField)

### Product
- name (CharField, required)
- category (ForeignKey to Category)
- price (DecimalField with 2 decimal places)
- description (TextField, optional)
- image (ImageField, optional, uploads to products/)
- created_at (DateTimeField, auto_now_add)

## Requirements Met

✅ Product model with all required fields
✅ Category model with ForeignKey relationship
✅ Views for adding and displaying products
✅ Admin panel registration
✅ Product listing page with name, price, image, and category
✅ Product detail page (optional task)
✅ Image upload support with Pillow
✅ Bootstrap styling for better UI

## Next Steps

1. Add more categories in the admin panel
2. Add products with images
3. Customize the templates as needed
4. Add more features like search, filtering, pagination
