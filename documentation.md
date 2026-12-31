# Project Documentation

# Intelligent Retail Inventory Billing Sales Analytics System

## 1. Introduction
The Intelligent Retail Inventory Billing Sales Analytics System is developed using Python. It helps retail businesses manage products, inventory, sales, and revenue.

## 2. Project Objectives
* Manage retail product information.
* Maintain product stock details.
* Process product sales.
* Calculate total sales revenue.
* Identify low-stock products.
* Store and compress sales records.

## 3. Project Architecture
The project is divided into separate modules:

* models: Defines product classes.
* services: Contains inventory and analytics operations.
* storage: Handles JSON and JSONL file operations.
* exceptions.py: Defines custom exceptions.
* main.py: Controls the application and menu.

## 4. Models Module
The product.py file contains three classes.

### Product Class

Stores basic product information:

* SKU
* Product name
* Price
* Stock quantity
*
### PhysicalProduct Class
Inherits from Product and adds product weight.

### DigitalProduct Class
Inherits from Product and represents digital products.

## 5. Storage Module
The StorageManager class handles data storage.

### Functions:

* load_products() – Reads product records.
* save_products() – Saves product records.
* save_sale() – Appends a sales record.
* load_sales() – Reads sales records.

## 6. Services Module
The InventoryService class manages inventory operations.

### Functions:

* add_product() – Adds a new product.
* get_products() – Retrieves all products.
* sell_product() – Processes product sales and updates stock.
* get_low_stock() – Identifies products with low stock.

The InventoryAnalytics class provides sales and stock analytics.

### Functions:

* total_revenue() – Calculates total sales revenue.
* recent_sales() – Displays recent sales.
* stock_status() – Shows product and stock totals.
* product_names() – Retrieves product names.

## 7. Exception Handling
The project uses exception handling to manage errors such as:

    * Invalid input values.
    * Duplicate product SKU.
    * Insufficient stock.
    * Missing product records.
    * Custom exceptions are defined in exceptions.py.

## 8. Main Module
The main.py file is the main entry point of the application.

It displays the menu and calls the appropriate functions based on the user's selection.

## 9. File Handling
The application uses JSON and JSON Lines files.

    * products.json – Stores product information.
    * sales.jsonl – Stores sales transactions.
    *sales.jsonl.gz – Stores compressed sales records.

## 10. Sales Record Compression
The application uses Python's gzip and shutil modules to compress sales records and reduce storage space.

## 11. Testing
The following operations were tested:

1. Add Product
2. View Products
3. Sell Product
4. View Low Stock Products
5. View Product Names
6. View Stock Status
7. Calculate Total Sales Revenue
8. View Recent Sales
9. Compress Sales Records

## 12. Conclusion
The project demonstrates Python programming concepts, object-oriented programming, file handling, exception handling, inventory management, and sales analytics through a console-based application.