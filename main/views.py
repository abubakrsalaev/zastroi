from django.shortcuts import redirect, render

from .models import Lead, Project


def home(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        phone = request.POST.get('phone', '').strip()
        message = request.POST.get('message', '').strip()

        if name and phone:
            Lead.objects.create(name=name, phone=phone, message=message)
            return redirect('/?sent=1#contacts')

    sent = request.GET.get('sent') == '1'
    published = Project.objects.filter(is_published=True)
    featured = (
        published.filter(is_featured=True).order_by('sort_order', 'id').first()
        or published.order_by('sort_order', 'id').first()
    )
    projects = published.order_by('sort_order', 'id')
    return render(
        request,
        'main/index.html',
        {'sent': sent, 'featured': featured, 'projects': projects},
    )
