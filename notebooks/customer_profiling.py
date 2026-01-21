
# customer_profiling.py

def get_customer_profile(customer_id: str) -> dict:
    """Get detailed profile for a specific customer."""
    try:
        customer = customers_df[customers_df['customer_id'] == customer_id]
        if customer.empty:
            return {"status": "error", "error_message": f"Customer {customer_id} not found"}

        cust_transactions = transactions_df[transactions_df['customer_id'] == customer_id]

        total_spent = float(cust_transactions['amount'].sum()) if not cust_transactions.empty else 0.0
        avg_transaction = float(cust_transactions['amount'].mean()) if not cust_transactions.empty else 0.0
        favorite_category = (
            str(cust_transactions['category'].mode()[0]) if not cust_transactions['category'].mode().empty else "Unknown"
        )

        if not cust_transactions.empty:
            last_purchase = pd.to_datetime(cust_transactions['date']).max()
            days_since_purchase = int((datetime.now() - last_purchase).days)
        else:
            days_since_purchase = None

        profile = {
            'customer_id': str(customer_id),
            'name': str(customer.iloc[0]['name']),
            'email': str(customer.iloc[0]['email']),
            'segment': str(customer.iloc[0]['segment']),
            'preferred_category': str(customer.iloc[0]['preferred_category']),
            'total_spent': round(total_spent, 2),
            'transaction_count': int(len(cust_transactions)),
            'avg_transaction_value': round(avg_transaction, 2),
            'favorite_category': favorite_category,
            'days_since_last_purchase': days_since_purchase,
            'return_rate': round(
                float(cust_transactions['returned'].sum()) / len(cust_transactions) * 100, 2
            ) if len(cust_transactions) > 0 else 0.0
        }

        return {"status": "success", "data": profile}

    except Exception as e:
        return {"status": "error", "error_message": str(e)}
