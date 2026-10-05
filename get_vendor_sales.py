import sqlite3
import pandas as pd
import logging
import warnings
warnings.filterwarnings('ignore')
from ingestion_db import ingest_db

logging.basicConfig(
    filename='logs/get_vendor_sales.log',
    level= logging.DEBUG,
    format= '%(asctime)s - %(levelname)s - %(message)s',
    filemode='a'
)

def create_vendor_sales(conn):    
    '''this function will merge the different tables creating final vendor_sales data'''
    vendor_sales= pd.read_sql("""with FreightSummary as
    (select VendorNumber, sum(Freight) as FreightCost from vendor_invoice group by VendorNumber),

    PurchaseSummary as
        (select 
           p.VendorNumber,
           p.VendorName,
           p.Brand,
           p.Description,
           p.PurchasePrice,
           pp.Volume,
           pp.Price as ActualPrice,
           sum(Quantity) as TotalPurchaseQuantity,
           sum(Dollars) as TotalPurchaseDollars
           from purchases p
           join purchase_prices pp
           on p.Brand=pp.Brand
           where p.PurchasePrice>0
           group by p.VendorNumber,
           p.VendorName,
           p.Brand,
           p.Description,
           p.PurchasePrice,
           pp.Volume,
           pp.Price),

    SalesSummary as 
          (select 
            VendorNo,
            Brand,
            sum(SalesDollars) as TotalSalesDollars,
            sum(SalesPrice) as TotalSalesPrice,
            sum(SalesQuantity) as TotalSalesQuantity,
            sum(ExciseTax) as TotalExciseTax
            from sales
            group by VendorNo,Brand)


    select
      ps.VendorNumber,
      ps.VendorName,
      ps.Brand,
      ps.Description,
      ps.PurchasePrice,
      ps.Volume,
      ps.ActualPrice,
      ps.TotalPurchaseQuantity,
      ps.TotalPurchaseDollars,
      ss.TotalSalesDollars,
      ss.TotalSalesPrice,
      ss.TotalSalesQuantity,
      ss.TotalExciseTax,
      fs.FreightCost
      from PurchaseSummary ps
      left join
      SalesSummary ss
      on ps.VendorNumber=ss.VendorNo
      and ps.Brand=ss.Brand
      left join FreightSummary fs
      on ps.VendorNumber=fs.VendorNumber
      order by TotalPurchaseDollars desc""",conn)

    return vendor_sales

def clean_data(vendor_sales):
    '''this function will clean the data'''
    
    #changing dtype
    vendor_sales['volume']= vendor_sales['volume'].astype('float64')
    
    #filling missing values with 0
    vendor_sales.fillna(0,inplace= True)
    
    #removing spaces from categorical column
    vendor_sales['vendor_name']=vendor_sales['vendor_name'].str.strip()
    
    #creating new columns for better analysin
    vendor_sales['gross_profit']= vendor_sales['total_sales_dollars']- vendor_sales['total_purchase_dollars']
    vendor_sales['profit_margin']=(vendor_sales['gross_profit']/vendor_sales['total_sales_dollars'])*100
    vendor_sales['stock_turnover']= vendor_sales['total_sales_quantity']/vendor_sales['total_purchase_quantity']
    vendor_sales['sales_to_purchase_ratio']= vendor_sales['total_sales_dollars']/vendor_sales['total_purchase_dollars']

    return vendor_sales

if __name__== '__main__':

    #creating database connection
    conn=sqlite3.connect('inventory.db')

    logging.info('Creating Vendor Sales Table....')
    sales_df= create_vendor_sales(conn)
    logging.info(sales_df.head())

    logging.info('Cleaning Data....')
    clean_df= clean_data(sales_df)
    logging.info(clean_df.head())

    logging.info('Ingesting Data....')
    ingest_db(clean_df,'vendor_sales',conn)
    logging.info('Completed')

    