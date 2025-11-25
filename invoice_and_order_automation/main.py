from controllers.invoice_order_controller import InvoiceOrderController
from builders.html_builder import build_invoice_html
from services.email_service import send_email
from configs.constants import TO_EMAILS

def main():
    invoice_df = InvoiceOrderController().fetch_invoice_data()

    if invoice_df.empty:
        print("No data found with cf_salesorderamount or cf_invoice_amount.")
        return

    html_body = build_invoice_html(invoice_df)

    send_email(
        subject="User Order/Invoice Report",
        html_body=html_body,
        to_email=TO_EMAILS
    )

if __name__ == "__main__":
    main()
