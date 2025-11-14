import razorpay
from django.conf import settings
from django.shortcuts import render

# Initialize Razorpay client
razorpay_client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))

def payment_page(request):
    amount = 100 * 100  # 100 rupees in paise
    currency = 'INR'
    receipt = 'receipt_001'

    try:
        order = razorpay_client.order.create({
            "amount": amount,
            "currency": currency,
            "receipt": receipt,
            "payment_capture": 1
        })
    except Exception as e:
        return render(request, "payment.html", {"error": str(e)})

    context = {
        'order_id': order['id'],
        'amount': amount,
        'razorpay_key': settings.RAZORPAY_KEY_ID,
        'currency': currency,
    }
    return render(request, "payment.html", context)
