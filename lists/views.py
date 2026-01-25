from django.shortcuts import redirect, render
from lists.models import Item, List
from django.db.models import Case, When, Value, IntegerField

def home_page(request):
    return render(request, 'home.html')

def view_list(request, list_id):
    list_ = List.objects.get(id=list_id)
    
    items = list_.item_set.annotate(
        priority_order=Case(
            When(priority='High', then=Value(1)),
            When(priority='Medium', then=Value(2)),
            When(priority='Low', then=Value(3)),
            output_field=IntegerField(),
        )
    ).order_by('priority_order') 

    return render(request, 'list.html', {'list': list_, 'items': items})

def new_list(request):
    list_ = List.objects.create()
    Item.objects.create(
        text=request.POST['item_text'], 
        priority=request.POST.get('item_priority', 'Medium'),
        list=list_
    )
    return redirect(f'/lists/{list_.id}/')

def add_item(request, list_id):
    list_ = List.objects.get(id=list_id)
    Item.objects.create(
        text=request.POST['item_text'], 
        priority=request.POST.get('item_priority', 'Medium'),
        list=list_
    )
    return redirect(f'/lists/{list_.id}/')