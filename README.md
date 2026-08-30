# Assignment 3 - Sales Analytics API

## Architecture

Azure Blob Storage
↓
Azure Function
↓
Read monthly revenue Parquet file
↓
Return JSON

## Azure Function

Function: sales_kpis

Endpoint:
https://salesanalyticsapi-rakesh.azurewebsites.net/api/sales_kpis

## Output

[
  {"Order_Month": "2022-03", "Monthly_Revenue": 98261.0},
  {"Order_Month": "2022-04", "Monthly_Revenue": 27581851.0},
  {"Order_Month": "2022-05", "Monthly_Revenue": 25119481.0},
  {"Order_Month": "2022-06", "Monthly_Revenue": 22602913.0}
]
