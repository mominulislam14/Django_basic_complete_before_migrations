from django.shortcuts import render

# Create your views here.

def bk(request):
    name = 'Golam Rabbi'
    payment_method = 'bkash'
    discount = '50%'
    condition = 'only first payment'

    # টেমপ্লেটে পাঠানোর জন্য একটি কনটেক্সট ডিকশনারি তৈরি করুন
    context = {
        'nam': name,
        'pay_method': payment_method,
        'disc': discount,
        'condi': condition,
        # আপনি চাইলে এখানে আরও ভ্যালু যোগ করতে পারেন
    }

    # 'payment-1.html' টেমপ্লেটটি রেন্ডার করার সময় কনটেক্সট ডিকশনারিটি পাস করুন
    return render(request, 'payment/payment-1.html', context)

def rk(request):
    # 'rk' ভিউয়ের জন্য যদি ডেটা পাঠানোর প্রয়োজন হয়, তাহলে একইভাবে 'context' তৈরি করে পাস করতে হবে।
    return render(request, 'payment/payment-2.html')




    