import pandas as pd 
import matplotlib.pyplot as plt 
 
print("Hello, world! It's Norah's home task.") 
 
"--- Bakery Sales Analysis ---" 
 
try: 
"    df = pd.read_csv('bakery_sales.csv')" 
"    print('First 6 months of sales data:')" 
"    print(df)" 
 
"    plt.figure(figsize=(10, 6))" 
"    plt.plot(df['Month'], df['Sales'], marker='o', linestyle='-')" 
"    plt.title('Bakery Sales Over 6 Months')" 
"    plt.xlabel('Month')" 
"    plt.ylabel('Sales ($)')" 
"    plt.grid(True)" 
"    plt.show()" 
"except FileNotFoundError:" 
"    print('Error: The file `bakery_sales.csv` was not found.')" 
"except Exception as e:" 
"    print(f'An error occurred: {e}')" 
