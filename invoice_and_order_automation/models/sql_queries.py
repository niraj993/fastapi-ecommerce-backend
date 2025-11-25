GET_INVOICE_DATA_SQL_QUERY = """
        SELECT u.name as SalesPerson ,u.id ,tbl_deals.created_at, tbl_deals.name, tbl_deals.cf_salesorderamount AS `Sales Amount`, tbl_deals.cf_invoice_amount AS `Invoice Amount`
        FROM tbl_deals join tbl_users u on tbl_deals.user_id = u.id
        WHERE cf_salesorderamount IS NOT NULL OR cf_invoice_amount IS NOT NULL;
    """