# 📦 Procurement Order Management System

A comprehensive procurement order management system built with Streamlit and Python. This application helps businesses track purchase orders, monitor delivery schedules, and analyze supplier performance.

## ✨ Features

### 📝 Order Management

- **Create New Orders**: Add purchase orders with detailed information including supplier, item details, quantities, pricing, and delivery dates
- **Order Tracking**: View all orders in a centralized dashboard with comprehensive details
- **Status Updates**: Update order status through multiple stages (Pending, Shipped, Completed, Delayed)
- **Auto-generated PO Numbers**: Automatic generation of unique purchase order numbers based on timestamp

### ⏰ Delivery Alerts

- **Delay Monitoring**: Automatically detect and highlight overdue orders
- **Delay Calculation**: Display the number of days each order is delayed
- **Real-time Status**: Filter out completed orders to focus on active deliveries
- **Visual Warnings**: Clear visual indicators for delayed shipments

### 📊 Supplier Performance Analytics

- **Performance Metrics**: Track total orders and on-time delivery counts per supplier
- **On-Time Delivery Rate**: Calculate and display delivery success rates as percentages
- **Visual Analytics**: Bar chart visualization of supplier performance comparison
- **Data-Driven Insights**: Make informed decisions based on supplier reliability

## 🛠️ Tech Stack

- **Framework**: [Streamlit](https://streamlit.io/) - Interactive web application framework
- **Database**: SQLite3 - Lightweight, file-based database
- **Data Processing**: [Pandas](https://pandas.pydata.org/) - Data manipulation and analysis
- **Visualization**: [Matplotlib](https://matplotlib.org/) - Statistical data visualization
- **Language**: Python 3.11+

## 📋 Prerequisites

- Python 3.11 or higher
- pip or uv (Python package installer)

## 🚀 Installation

### Option 1: Using uv (Recommended)

```bash
# Clone the repository
git clone https://github.com/yourusername/procurement-order-management-system.git
cd procurement-order-management-system

# Install uv if you haven't already
pip install uv

# Install dependencies
uv sync
```

### Option 2: Using pip

```bash
# Clone the repository
git clone https://github.com/yourusername/procurement-order-management-system.git
cd procurement-order-management-system

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install streamlit pandas matplotlib sqlite-utils
```

## 🎯 Usage

### Starting the Application

```bash
# If using uv
uv run streamlit run app.py

# If using pip
streamlit run app.py
```

The application will automatically open in your default web browser at `http://localhost:8501`

### Application Workflow

1. **新增訂單 (Add Orders)**

   - Fill in supplier information
   - Enter item details and quantities
   - Set delivery dates
   - Add optional remarks
   - Submit to create order

2. **訂單清單 (Order List)**

   - View all orders in a table format
   - Select orders from dropdown
   - Update order status as needed
   - Track order progression

3. **交期警示 (Delivery Alerts)**

   - Automatically shows delayed orders
   - Displays delay duration in days
   - Filters out completed orders
   - Provides visual warnings

4. **供應商績效 (Supplier Performance)**
   - View supplier statistics
   - Analyze on-time delivery rates
   - Compare supplier performance
   - Make data-driven decisions

## 📁 Project Structure

```
procurement-order-management-system/
├── app.py                 # Main Streamlit application
├── pyproject.toml         # Project dependencies and metadata
├── uv.lock               # Dependency lock file
├── README.md             # Project documentation
├── .gitignore            # Git ignore rules
├── .python-version       # Python version specification
├── db/
│   └── orders.db         # SQLite database file
└── utils/
    └── db_helper.py      # Database helper functions
```

## 🗄️ Database Schema

The application uses SQLite with the following schema:

```sql
CREATE TABLE orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    po_number TEXT,           -- Purchase Order Number
    supplier TEXT,            -- Supplier Name
    item TEXT,                -- Item/Part Name
    quantity INTEGER,         -- Order Quantity
    unit TEXT,                -- Unit of Measurement
    unit_price REAL,          -- Price per Unit
    total_price REAL,         -- Total Order Price
    order_date TEXT,          -- Order Creation Date
    delivery_date TEXT,       -- Expected Delivery Date
    status TEXT,              -- Order Status
    remarks TEXT              -- Additional Notes
);
```

## 🔧 Configuration

The application initializes the database automatically on first run. No additional configuration is required.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 👤 Author

**Your Name**

- GitHub: [@weiweiyeih](https://github.com/weiweiyeih)

## 🙏 Acknowledgments

- Built with [Streamlit](https://streamlit.io/)
- Data analysis powered by [Pandas](https://pandas.pydata.org/)
- Visualizations created with [Matplotlib](https://matplotlib.org/)

## 📧 Contact

For questions or feedback, please open an issue on GitHub.

---

Made with ❤️ using Python and Streamlit
