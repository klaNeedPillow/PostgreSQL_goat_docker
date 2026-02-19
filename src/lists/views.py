from django.shortcuts import redirect, render
from django.core.exceptions import ValidationError
from lists.models import Item, List

def home_page(request):
    return render(request, 'home.html')

def view_list(request, list_id):
    our_list = List.objects.get(id=list_id)
    error = None

    if request.method == 'POST':
        try:
            # ดึงค่ามาทั้ง text และ priority
            item = Item(
                text=request.POST['item_text'], 
                priority=request.POST.get('item_priority', ''), # เพิ่มบรรทัดนี้
                list=our_list
            )
            item.full_clean()
            item.save()
            return redirect(f'/lists/{our_list.id}/')
        except ValidationError:
            error = "You can't have an empty list item"

    return render(request, 'list.html', {'list': our_list, 'error': error})

def new_list(request):
    list_ = List.objects.create()
    item = Item(
        text=request.POST['item_text'],
        priority=request.POST.get('item_priority', ''),
        list=list_
    )
    try:
        item.full_clean()
        item.save()
    except ValidationError:
        list_.delete() # ถ้าสร้าง item แรกไม่ผ่าน ให้ลบ list ทิ้งด้วย
        error = "You can't have an empty list item"
        return render(request, 'home.html', {"error": error})
    return redirect(f'/lists/{list_.id}/')