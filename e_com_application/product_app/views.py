from urllib import request

from django.shortcuts import render
from django.http.response import  HttpResponse
from django.views.decorators.csrf import csrf_exempt


from.models import *
@csrf_exempt
def add_product(request):
    if request.method == 'POST':
        id = request.POST.get('id')
        p_name = request.POST.get('p_name')
        p_type = request.POST.get('p_type')
        p_price = request.POST.get('p_price')
        p_quantity = request.POST.get('p_quantity')
        data=ProductModel.objects.create(
            id=id,
            p_name=p_name,
            p_type=p_type,
            p_price=p_price,
            p_quantity=p_quantity
        )
        return render(request, "success.html",{'message':'Product added successfully'})
    return render(request, "add_product.html")



def view_all_products(request):
    data=ProductModel.objects.all().values()
    return render(request, "productlists.html",{'data':list(data)})

def del_by_id(request,id):
    data=ProductModel.objects.get(id=id)
    data.delete()
    return render(request, "success1.html",{'message':'Product deleted successfully'})

# def add_to_cart(request):
#     data=ProductModel.objects.get(id=id)
#     return render(request, "addtocart.html",{'message':'Product added successfully'})

def add_to_cart(request, id):

    product = ProductModel.objects.get(id=id)

    data=Cart.objects.create(
        product_id = product.id,
        p_price = product.p_price
    )

    return render(request, 'addtocart.html', {
        'message': 'Product added successfully',
        'data': product,
        'product': data,
    })

def delete_from_cart(request, id):
    product = Cart.objects.get(cart_id=id)
    product.delete()
    return render(request, 'success2.html', {
        'message': 'Product deleted successfully',
    })