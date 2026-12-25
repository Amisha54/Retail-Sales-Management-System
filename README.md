# Retail Sales Management System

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
cd Retail-Sales-Management-System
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

## Screenshots

<img width="1902" height="882" alt="Screenshot 2026-12-11 100222" src="https://github.com/user-attachments/assets/df3a77ee-a168-4d35-b85f-07983eb0402b" />
<img width="1903" height="818" alt="Screenshot 2026-12-11 095932" src="https://github.com/user-attachments/assets/33e541e3-2b67-4f62-bc25-f810057192a1" />
<img width="1902" height="897" alt="Screenshot 2026-12-11 095838" src="https://github.com/user-attachments/assets/ce69c917-3ab7-482d-bcdb-a453b0864fb1" />
<img width="1897" height="847" alt="Screenshot 2026-12-11 095750" src="https://github.com/user-attachments/assets/57a3a6bb-014f-467d-a1a2-5d3beaf97b20" />
<img width="1915" height="856" alt="Screenshot 2026-12-11 011929" src="https://github.com/user-attachments/assets/01b046e5-b7d1-423a-b28e-0850cf7cd8f2" />
<img width="1902" height="898" alt="Screenshot 2026-12-10 132446" src="https://github.com/user-attachments/assets/05635e79-7448-4f56-87d6-cb7823aad16f" />

## Author

**Amisha Kumari**

GitHub: https://github.com/Amisha54

© 2026 Amisha Kumari. All Rights Reserved.
