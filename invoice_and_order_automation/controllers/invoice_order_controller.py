import pandas as pd
from models.db_engine import engine
 

from models.sql_queries import GET_INVOICE_DATA_SQL_QUERY



class InvoiceOrderController:

    def __init__(self,db_engine = engine)->None:
        self.db_engine = db_engine
    

    
    def fetch_invoice_data(self, sql_query: str = GET_INVOICE_DATA_SQL_QUERY) -> pd.DataFrame:
      df = pd.read_sql(sql=sql_query, con=self.db_engine)
      df = df.rename(columns={
          "created_at": "Date",
          "name": "Name"
      })
      return df[["SalesPerson", "Date", "Name", "Sales Amount", "Invoice Amount"]]


  





