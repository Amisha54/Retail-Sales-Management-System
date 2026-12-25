# Retail Sales Management and Analytics System

A Python-based Retail Sales Management and Analytics System developed using Streamlit and MySQL. The application helps manage retail products, sales records, inventory, and analyze business performance through an interactive dashboard.

## Key Features

- **Admin Authentication:** Secure admin login with password hashing.
- **Product Management:** Manage product details and inventory.
- **Sales Management:** Add, view, and manage sales records.
- **Inventory Management:** Automatic stock updates based on sales transactions.
- **Interactive Dashboard:** Displays 5 KPI cards and multiple data visualizations.
- **Dynamic Filters:** Filter sales data by Year, City, Store, Category, Payment Mode, and Customer Type.
- **Data Import & Export:** Import sales data from CSV and export filtered records.
- **Business Insights:** Analyze sales trends, customer behavior, and product performance.

## Technologies Used

- Python
- Streamlit
- MySQL
- Pandas
- Plotly
- SQL

## Project Structure

```text
Retail-Sales-Management-System/
│
├── main.py
├── product.py
├── sales.py
├── core/
│   ├── admin.py
│   └── db_connection.py
├── interface/
│   └── login.py
├── system.sql
├── requirements.txt
└── README.md
```

## Installation & Setup

1. Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/Retail-Sales-Management-and-Analytics-System.git
```

2. Open the project folder:

```bash
cd Retail-Sales-Management-and-Analytics-System
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create the MySQL database by executing `system.sql` in MySQL.

5. Configure your MySQL connection using your local database credentials.

6. Run the application:

```bash
python -m streamlit run main.py
```

## Future Enhancements

- Sales forecasting
- Advanced business analytics
- Additional reporting features

## Author

**Amisha Kumari**

GitHub: https://github.com/Amisha54

© 2026 Amisha Kumari. All Rights Reserved.
