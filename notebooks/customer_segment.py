
# customer segment

def segment_customers() -> dict:
    """Segment customers into behavior-based categories."""
    try:
        segments = {
            'high_value': [],
            'at_risk': [],
            'new_customers': [],
            'loyal': [],
            'one_time': []
        }

        for customer_id in customers_df['customer_id'].head(50):
            profile_resp = get_customer_profile(customer_id)
            if profile_resp['status'] != 'success':
                continue
            
            profile = profile_resp['data']
            total_spent = float(profile.get('total_spent', 0))
            transaction_count = int(profile.get('transaction_count', 0))
            days_since_last = profile.get('days_since_last_purchase')

            # Segment logic
            if transaction_count == 1:
                segments['one_time'].append(str(customer_id))
            elif transaction_count > 5:
                segments['loyal'].append(str(customer_id))
            elif 2 <= transaction_count <= 5:
                segments['new_customers'].append(str(customer_id))

            if total_spent > 1000:
                segments['high_value'].append(str(customer_id))

            if days_since_last is not None and days_since_last > 90:
                segments['at_risk'].append(str(customer_id))

        return {"status": "success", "data": segments}

    except Exception as e:
        return {"status": "error", "error_message": str(e)}
