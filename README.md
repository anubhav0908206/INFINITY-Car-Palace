# 🚗 Infinity Car Palace

A Django web application for a car detailing, servicing and customization shop. Customers can browse services, create an account, share their details and send insurance enquiries, all from one place.

---

## ✨ Features

- **Modern landing page** with a fixed navbar, hero background and animated heading
- **User authentication**: register, login, logout and forgot password
- **User dropdown menu** in the navbar showing the username with Settings and Logout (Login and Signin for guests)
- **Service pages**: interior, exterior, washing, servicing, engine, brake, AC, paint, dent, alloys, repair, plastic, metal and more
- **Customer details form** that stores name, contact and age in the database
- **Insurance enquiry form** (car or bike, first party or third party policy)
- **Data page** to view submitted customer details
- **Info pages**: About, Category, Contact, Help
- **Responsive footer** with contact details, services, major brands and quick links

---

## 🛠️ Tech Stack

| Layer     | Technology                  |
|-----------|-----------------------------|
| Backend   | Python, Django 5.2          |
| Frontend  | HTML, CSS, JavaScript       |
| Database  | Django ORM Model            |
| Templates | Django Template Language    |

---

## 📁 Project Structure

```
INFINITY-Car-Palace/
├── manage.py
├── project/            # Django project settings and root URLs
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── myapp/              # Main app: views, models, urls
│   ├── views.py
│   ├── models.py
│   └── urls.py
├── templates/          # HTML templates
└── static/             # CSS, JS and images (static/asset/)
```

> Folder names may differ slightly in your copy. Adjust this section to match your repo.

---

## 🔗 Main Routes

| URL           | Description                 |
|---------------|-----------------------------|
| `/`           | Landing page                |
| `/home`       | Home with navbar            |
| `/about`      | About us                    |
| `/category`   | Service categories          |
| `/contact`    | Contact page                |
| `/register`   | Create a new account        |
| `/login`      | Login                       |
| `/logout`     | Logout                      |
| `/forget`     | Forgot password             |
| `/form`       | Customer details form       |
| `/insurance`  | Insurance enquiry form      |
| `/admin`      | Django admin panel          |

---

## 🧰 Services Offered

- Car Painting
- Car Washing
- Interior Detailing
- Engine Diagnostics

**Major brands:** Suzuki, Land Rover, Hyundai, Toyota

---

## 🗺️ Roadmap

- [ ] Settings page (update email and password)
- [ ] AI chatbot for customer questions and booking help
- [ ] Email-based password reset
- [ ] Restrict the customer data page to staff users
- [ ] Production deployment setup

---

## 🔒 Security Notes

Before deploying this project publicly:

- Move `SECRET_KEY` to an environment variable and never commit real keys
- Set `DEBUG = False` and configure `ALLOWED_HOSTS`
- Do not commit `db.sqlite3` or any `.env` files (add them to `.gitignore`)

---

## 🤝 Contributing

Contributions, issues and feature requests are welcome.

1. Fork the repository
2. Create a branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "Add your feature"`
4. Push to the branch: `git push origin feature/your-feature`
5. Open a Pull Request

---

## 📄 License

This project is for learning and personal use. Add a license of your choice (for example MIT) if you want others to reuse it.

---

## 👤 Author

**anubhav0908206**
GitHub: [@anubhav0908206](https://github.com/anubhav0908206)

© 2025 INFINITY. All Rights Reserved.
