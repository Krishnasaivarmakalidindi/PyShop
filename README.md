# PyShop - Django E-Commerce Store

A modern, responsive e-commerce web application built with **Django 6.0** and **Bootstrap 5**. PyShop provides a complete platform for managing and selling products with an intuitive user interface and a powerful admin panel.

## 🎯 Project Description

PyShop is a lightweight e-commerce platform designed to help small to medium-sized businesses sell products online. It features a beautiful product catalog with a responsive grid layout, shopping cart functionality, and a comprehensive Django admin panel for product and order management.

Whether you're building your first online store or need a quick e-commerce solution, PyShop provides all the essential features with clean, maintainable code.

## ✨ Features

- **Responsive Product Grid** – Display products in a beautiful 2-4 column responsive layout
- **Product Management** – Full CRUD operations through Django admin panel
- **Stock Tracking** – Real-time inventory management with stock status indicators
- **Shopping Cart** – Add to cart functionality with visual feedback and toast notifications
- **Modern UI/UX** – Professional design with hover effects, smooth animations, and icons
- **Admin Dashboard** – Complete Django admin interface for managing products and offers
- **Product Ratings** – Star rating system for products
- **Pricing Display** – Formatted price display with rupee symbol support
- **Search Ready** – Admin search and filtering capabilities
- **Mobile Optimized** – Fully responsive design for all devices
- **Database Ready** – SQLite database with Django ORM for data persistence

## 📁 Project Structure

```
Pyshop/
├── .venv/                          # Virtual environment (auto-created)
├── Pyshop/                         # Main Django project folder
│   ├── Pyshop/                    # Project settings package
│   │   ├── __init__.py
│   │   ├── settings.py            # Django configuration
│   │   ├── urls.py                # Main URL routing
│   │   ├── asgi.py
│   │   └── wsgi.py
│   ├── products/                  # Products app
│   │   ├── migrations/            # Database migrations
│   │   │   └── __init__.py
│   │   ├── templates/             # HTML templates
│   │   │   ├── base.html          # Base template with navbar and styles
│   │   │   └── index.html         # Products listing page
│   │   ├── static/                # CSS, JS, images (optional)
│   │   ├── __init__.py
│   │   ├── admin.py               # Admin configuration
│   │   ├── apps.py
│   │   ├── models.py              # Product and Offer models
│   │   ├── views.py               # View functions
│   │   ├── urls.py                # App URL routing
│   │   └── tests.py
│   ├── manage.py                  # Django management script
│   ├── db.sqlite3                 # SQLite database (auto-created)
│   └── requirements.txt           # Python dependencies
├── README.md                       # This file
└── .gitignore                      # Git ignore patterns
```

## 📋 Requirements

- **Python**: 3.10 or higher
- **Operating System**: Windows, macOS, or Linux
- **Package Manager**: pip (comes with Python)

### Python Packages

```
Django==6.0
```

All dependencies are listed in `requirements.txt` and installed automatically during setup.

## 🚀 Installation Instructions

### Step 1: Clone or Download the Project

```bash
# If using git
git clone <repository-url>
cd Pyshop

# Or download and extract the ZIP file
cd Pyshop
```

### Step 2: Create and Activate Virtual Environment

**On Windows:**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**On macOS/Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

Or install Django directly:
```bash
pip install Django==6.0
```

### Step 4: Apply Database Migrations

Navigate to the project directory:
```bash
cd Pyshop
```

Run migrations to create database tables:
```bash
python manage.py migrate
```

### Step 5: Create a Superuser (Admin Account)

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account:
- Username: `admin` (or your choice)
- Email: `your-email@example.com`
- Password: Enter a strong password

### Step 6: Start the Development Server

```bash
python manage.py runserver
```

You should see:
```
Starting development server at http://127.0.0.1:8000/
```

## 📖 Usage Instructions

### Viewing the Products Page

1. Open your browser and go to: `http://127.0.0.1:8000/products/`
2. You'll see the product listing page with:
   - Responsive grid layout
   - Product images with fallback placeholders
   - Star ratings
   - Price with rupee symbol
   - Stock status badges
   - "Add to Cart" buttons

### Adding Products

Products are managed through the Django Admin Panel:

1. Navigate to: `http://127.0.0.1:8000/admin/`
2. Log in with your superuser credentials
3. Click on **Products** to add new products
4. Fill in the details:
   - **Name**: Product name (e.g., "Wireless Mouse")
   - **Price**: Product price (e.g., 499.99)
   - **Stock**: Number of units available
   - **Image URL**: Link to product image (use placeholder if none available)

### Managing Offers

1. In the Admin Panel, click **Offers**
2. Create promotional offers with:
   - **Code**: Discount code (e.g., "SAVE10")
   - **Description**: What the offer is about
   - **Discount**: Discount percentage or amount

### Shopping Features

- Click "Add to Cart" to add a product
- A green toast notification appears confirming the action
- The cart icon in the navbar updates with item count
- Stock status changes for out-of-stock items (button becomes disabled)

### Sample Product Data

Here's example data to add for testing:

```
Product 1:
- Name: Wireless Mouse
- Price: 499.00
- Stock: 25
- Image URL: https://via.placeholder.com/200

Product 2:
- Name: USB-C Cable
- Price: 299.00
- Stock: 50
- Image URL: https://via.placeholder.com/200

Product 3:
- Name: Laptop Stand
- Price: 1299.00
- Stock: 5
- Image URL: https://via.placeholder.com/200
```

## ⚙️ Configuration

### Environment Variables (Optional)

Currently, PyShop uses default settings. To customize:

1. Open `Pyshop/settings.py`
2. Modify these common settings:

```python
# Debug mode (set to False in production)
DEBUG = True

# Allowed hosts (add your domain in production)
ALLOWED_HOSTS = ['127.0.0.1', 'localhost']

# Secret key (generate a new one for production)
SECRET_KEY = 'your-secret-key-here'
```

### Database Configuration

By default, PyShop uses SQLite. To use PostgreSQL or MySQL:

1. Install the database driver: `pip install psycopg2` (PostgreSQL)
2. Update `DATABASES` in `settings.py`
3. Run migrations again

## 🐛 Troubleshooting

### Issue: "django-admin: The term 'django-admin' is not recognized"

**Solution**: Use the virtual environment Python with the Django module:
```powershell
.venv\Scripts\python.exe -m django startproject MyProject
```

### Issue: "ModuleNotFoundError: No module named 'django'"

**Solution**: Install Django and ensure your virtual environment is activated:
```bash
pip install Django==6.0
```

### Issue: "TemplateSyntaxError" in products page

**Solution**: Clear Django template cache and restart the server:
1. Stop the server (Ctrl+C)
2. Delete `__pycache__` folders
3. Restart: `python manage.py runserver`

### Issue: "Product images not loading"

**Solution**: PyShop has built-in placeholder generation. Check:
1. Image URLs are valid and accessible
2. The image URL field contains full http/https URL
3. If using local images, configure Django static files properly

### Issue: Database locked or "table doesn't exist"

**Solution**: Reset the database:
```bash
# Delete db.sqlite3
rm db.sqlite3  # or delete manually on Windows

# Recreate database
python manage.py migrate
python manage.py createsuperuser
```

### Issue: Port 8000 already in use

**Solution**: Run on a different port:
```bash
python manage.py runserver 8001
```

## 🔮 Future Improvements

- **User Authentication**: Customer login and registration system
- **Shopping Cart Persistence**: Save cart in database/session
- **Checkout System**: Complete order processing and payment integration
- **Search & Filtering**: Advanced product search with filters
- **User Reviews**: Customer ratings and reviews system
- **Wishlist**: Save favorite products
- **Order History**: Track customer orders
- **Email Notifications**: Order confirmation and shipping updates
- **API Integration**: REST API for mobile apps
- **Analytics Dashboard**: Sales and traffic analytics
- **Multi-language Support**: Internationalization (i18n)
- **Product Categories**: Organize products by category
- **Discounts & Coupons**: Advanced promotional system
- **Inventory Alerts**: Low stock notifications
- **Performance Optimization**: Caching and CDN integration

## 🤝 Contributing Guidelines

We welcome contributions! Here's how to contribute:

### Steps to Contribute

1. **Fork the Repository**
   ```bash
   git clone <your-fork-url>
   cd Pyshop
   ```

2. **Create a Feature Branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make Your Changes**
   - Follow PEP 8 code style
   - Add comments for complex logic
   - Write clean, readable code

4. **Test Your Changes**
   ```bash
   python manage.py runserver
   # Manually test the feature
   ```

5. **Commit Your Changes**
   ```bash
   git add .
   git commit -m "Add your clear commit message"
   ```

6. **Push to Your Fork**
   ```bash
   git push origin feature/your-feature-name
   ```

7. **Create a Pull Request**
   - Describe your changes clearly
   - Reference any related issues

### Code Style Guidelines

- Use meaningful variable and function names
- Add docstrings to functions
- Keep functions small and focused
- Follow Django best practices
- Use type hints where possible

## 📄 License

This project is licensed under the **MIT License** - see the LICENSE file for details.

You are free to:
- Use this project for personal or commercial purposes
- Modify and distribute the code
- Use it in closed-source applications

With the requirement to:
- Include the license notice in any copies or distributions

## 👤 Author & Contact Information

**Project Creator**: Varma  
**Email**: varmatowork8642@gmail.com  
**GitHub**: [Your GitHub Profile]  
**Portfolio**: [Your Portfolio URL]

### Support

For issues, questions, or suggestions:
1. Open an issue on GitHub
2. Email the author directly
3. Check the Troubleshooting section above

### Acknowledgments

- Built with [Django](https://www.djangoproject.com/)
- Styled with [Bootstrap 5](https://getbootstrap.com/)
- Icons from [Bootstrap Icons](https://icons.getbootstrap.com/)
- Inspired by modern e-commerce platforms

---

**Happy Coding! 🚀**

---

## Quick Start Command Summary

```bash
# Activate virtual environment
.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Run migrations
cd Pyshop
python manage.py migrate

# Create admin user
python manage.py createsuperuser

# Start server
python manage.py runserver

# Visit in browser
# http://127.0.0.1:8000/products/     (Products Page)
# http://127.0.0.1:8000/admin/        (Admin Panel)
```

---

**Last Updated**: December 14, 2025  
**Version**: 1.0.0
