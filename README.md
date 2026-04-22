# AutoMart - Premium Automotive Parts E-Commerce

A Django-based automotive e-commerce platform for managing and selling car parts.

## Features

- Automotive parts catalog with categories (Engine Parts, Brake System, Suspension, Electrical)
- Add, edit, and delete automotive parts
- Product detail pages with automotive styling
- User authentication (login/signup forms)
- Responsive automotive-themed UI with custom CSS/JS
- Stock level indicators
- Interactive animations and effects

## Automotive Theme Features

- **Dark automotive color scheme** with red accents
- **Car-themed icons and emojis** throughout the interface
- **Interactive animations** simulating engine sounds and car movements
- **Custom alerts** with automotive messaging
- **Form validation** with automotive-themed feedback
- **Stock indicators** with color-coded availability
- **Responsive design** optimized for automotive part browsing

## Setup

1. Install dependencies:
   ```bash
   pip install django
   ```

2. Run migrations:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

3. Create sample automotive data (optional):
   ```bash
   python manage.py shell
   ```
   Then in shell:
   ```python
   from crudapp.models import Category, Product
   # Sample data is already created with automotive parts
   ```

4. Run the server:
   ```bash
   python manage.py runserver
   ```

5. Visit http://127.0.0.1:8000/

## URLs

- `/` - Home page with automotive parts catalog
- `/products/add/` - Add new automotive part
- `/products/<id>/` - Automotive part details
- `/products/<id>/edit/` - Edit automotive part
- `/products/<id>/delete/` - Delete automotive part
- `/login/` - Login page
- `/signup/` - Signup page

## Sample Automotive Parts

- **Engine Parts**: High-Performance Oil Filter ($24.99)
- **Brake System**: Ceramic Brake Pads ($89.99)
- **Suspension**: Shock Absorbers ($149.99)
- **Electrical**: LED Headlight Kit ($199.99)

## Models

- **Category**: Automotive part categories
- **Product**: Automotive parts with name, description, price, category, stock

## Technologies Used

- **Django**: Web framework
- **Bootstrap 5**: Responsive UI framework
- **Custom CSS**: Automotive-themed styling
- **Vanilla JavaScript**: Interactive automotive effects
- **SQLite**: Database (development)</content>
<parameter name="filePath">/home/emobilis/Desktop/crudproject/README.md