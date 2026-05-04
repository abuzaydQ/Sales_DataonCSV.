import pandas as pd

# Load the dataset using Pandas
dfSales = pd.read_csv('sales_data.csv')

# Display the first 5 rows
print(dfSales.head())

# Check the shape of the dataset
print(dfSales.shape)

# Display column names
print(list(dfSales.columns))

# Check for missing values
print(dfSales.isnull())

# Data Analysis
# What is the total revenue?
print(dfSales['Revenue'].sum())

# What is the average units sold?
print(dfSales['Units_Sold'].mean())

# Find the maximum and minimum revenue
maximun_revenue = dfSales['Revenue'].max()
print(maximun_revenue)

minimum_revenue = dfSales['Revenue'].min()
print(minimum_revenue)

# Count how many records exist per region
print(dfSales['Region'].value_counts())

# Count how many times each product appears
print(dfSales['Product'].value_counts())

# Filtering
# Show all sales where Units_Sold > 5
UnitSoldGreater5 = dfSales[dfSales['Units_Sold']>5]
print(UnitSoldGreater5)

# Show sales in the North region only
SalesInNorth = dfSales[dfSales['Region'] == 'North']
print(SalesInNorth)

# Filter data where Product = Laptop
ProductIsLaptop = dfSales[dfSales['Product'] == 'Laptop']
print(ProductIsLaptop)

# Show rows where Revenue > 3000
RevenueAbove3000 = dfSales[dfSales['Revenue'] > 3000]
print(RevenueAbove3000)

# Grouping (Very Important)
# Total revenue per Region
TotalRevPerReg = dfSales.groupby('Region')['Revenue'].sum()
print(TotalRevPerReg)

# Total units sold per Product
TotUnitSold = dfSales.groupby('Product')['Units_Sold'].sum()
print(TotUnitSold)

# Average revenue per Product
AverageRevPerProduct = dfSales.groupby('Product')['Revenue'].mean()
print(AverageRevPerProduct)

# Which region has the highest total revenue?
HighestTotalRevByReg = TotalRevPerReg.max()
print(HighestTotalRevByReg)

#  New Columns
#  Create a new column:
# Profit = Revenue - (Units_Sold × 200) (assume cost price = 200)
dfSales['Profit'] = dfSales['Revenue'] - (dfSales['Units_Sold'] * 200)

# Display dataset with the new column
print(dfSales)

# Sorting
# Sort data by Revenue (descending)
SortedRevByDes = dfSales.sort_values('Revenue', ascending=False)
print(SortedRevByDes)

# Sort by Units_Sold (ascending)
SortedUnits_soldAsc = dfSales.sort_values('Units_Sold', ascending=True)
print(SortedUnits_soldAsc)