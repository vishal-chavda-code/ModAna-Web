from django.conf import settings
from django.core.mail import send_mail
from django.shortcuts import redirect, render

from .forms import ContactForm


def home(request):
    return render(request, "pages/home.html")


def tab1(request):
    return render(request, "pages/tab1.html")


def tab2(request):
    return render(request, "pages/tab2.html")


def tab3(request):
    return render(request, "pages/tab3.html")


def tools(request):
    return render(request, "pages/tools.html")


def about(request):
    return render(request, "pages/about.html")


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            send_mail(
                subject=f"[Site] {data['subject']}",
                message=(
                    f"From: {data['name']} <{data['email']}>\n\n"
                    f"{data['message']}"
                ),
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.CONTACT_EMAIL],
                fail_silently=False,
            )
            return redirect("contact_success")
    else:
        form = ContactForm()
    return render(request, "pages/contact.html", {"form": form})


def contact_success(request):
    return render(request, "pages/contact_success.html")
