# Intelligent Retail Inventory Billing Sales Analytics System

## Project Overview
       
    The Intelligent Retail Inventory Billing Sales Analytics System is a Python-based application designed to manage retail products, inventory, sales, and sales analytics.

It provides a console-based interface to perform product management, billing operations, stock monitoring, and sales analysis.

## Technologies Used

   * Programming Language: Python
   * IDE: Visual Studio Code
   * Data Storage: JSON and JSON Lines (JSONL)
   * Libraries: json, os, gzip, shutil


# Project Features

    1.Add Standard Products
    2.Add Physical Products
    3.Add Digital Products
    4.View All Products
    5.Sell Products
    6.View Low Stock Products
    7.View Product Names
    8.View Stock Status
    9.View Total Sales Revenue
    10.View Recent Sales
    11.Compress Sales Records


# Project Folder Structure

Intelligent_Retail_System/
│
├── data/
│   ├── products.json
│   ├── sales.jsonl
│   └── sales.jsonl.gz
│
├── models/
│   ├── __init__.py
│   └── product.py
│
├── services/
│   ├── __init__.py
│   └── inventory.py
│
├── storage/
│   ├── __init__.py
│   └── manager.py
│
├── exceptions.py
├── main.py
└── README.md


## Installation and Execution

### Step 1: Install Python
Install Python on your computer.

### Step 2: Open the Project
Open the project folder in Visual Studio Code.

### Step 3: Run the Application
Open the VS Code terminal and execute:

python main.py

### Step 4: Use the Menu
Select the required option from the application menu and follow the instructions.

## Data Storage
* products.json stores product information.
* sales.jsonl stores individual sales records.
* sales.jsonl.gz stores the compressed sales records.

## Object-Oriented Programming Concepts

The project uses:

* Classes and Objects
* Inheritance
* Method Overriding
* Encapsulation
* Exception Handling
* File Handling

## Conclusion
The Intelligent Retail Inventory Billing Sales Analytics System helps manage retail inventory and sales operations through a simple Python console application. It supports product management, stock tracking, sales recording, revenue calculation, and sales record compression.