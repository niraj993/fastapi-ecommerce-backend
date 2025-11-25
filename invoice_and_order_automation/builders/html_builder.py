import pandas as pd

def build_invoice_html(df: pd.DataFrame) -> str:
    df = df.copy()  # avoid SettingWithCopyWarning

    # Format Date column to string as 'dd-mm-yyyy'
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce').dt.strftime('%d-%m-%Y')

    # Convert amounts to numeric
    df['Sales Amount'] = pd.to_numeric(df['Sales Amount'], errors='coerce').fillna(0)
    df['Invoice Amount'] = pd.to_numeric(df['Invoice Amount'], errors='coerce').fillna(0)

    # Totals
    total_order = df['Sales Amount'].sum()
    total_invoice = df['Invoice Amount'].sum()

    html_table = """
    <table style="border-collapse:collapse;width:100%;font-family:Arial,sans-serif;">
        <thead>
            <tr>
                <th style="background-color:#003366; color:#ffffff; border:1px solid #cccccc; padding:12px 8px;">Sales Person</th>
                <th style="background-color:#003366; color:#ffffff; border:1px solid #cccccc; padding:12px 8px;">Date</th>
                <th style="background-color:#003366; color:#ffffff; border:1px solid #cccccc; padding:12px 8px;">Name</th>
                <th style="background-color:#003366; color:#ffffff; border:1px solid #cccccc; padding:12px 8px;">Sales Amount</th>
                <th style="background-color:#003366; color:#ffffff; border:1px solid #cccccc; padding:12px 8px;">Invoice Amount</th>
            </tr>
        </thead>
        <tbody>
    """

    for _, row in df.iterrows():
        html_table += f"""
            <tr>
                <td style="border:1px solid #dddddd;padding:8px;">{row['SalesPerson']}</td>
                <td style="border:1px solid #dddddd;padding:8px;">{row['Date']}</td>
                <td style="border:1px solid #dddddd;padding:8px;">{row['Name']}</td>
                <td style="border:1px solid #dddddd;padding:8px;">₹{row['Sales Amount']:,.2f}</td>
                <td style="border:1px solid #dddddd;padding:8px;">₹{row['Invoice Amount']:,.2f}</td>
            </tr>
        """

    html_table += f"""
            <tr style="font-weight:bold; background-color:#f2f2f2;">
                <td colspan="3" style="border:1px solid #dddddd;padding:8px;">Total</td>
                <td style="border:1px solid #dddddd;padding:8px;">₹{total_order:,.2f}</td>
                <td style="border:1px solid #dddddd;padding:8px;">₹{total_invoice:,.2f}</td>
            </tr>
        </tbody>
    </table>
    """

    return f"""
        <html>
            <body style="font-family:Arial, sans-serif; color:#333;">
                <p>Dear Team,</p>
                <p>
                    Please find below the invoice and sales report highlighting users with available 
                    <strong>Sales Amount</strong> or <strong>Invoice Amount</strong> values.
                </p>
                <p>
                    This summary includes details such as Sales Person, Transaction Date, Customer Name, 
                    and their respective sales and invoice amounts.
                </p>
                {html_table}
                <p>If you have any questions or need clarifications, feel free to get in touch.</p>
                <p>Warm regards,<br><strong>Tech Team</strong></p>
            </body>
        </html>
    """
