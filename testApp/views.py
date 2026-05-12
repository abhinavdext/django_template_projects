from django.shortcuts import render

# Create your views here.
import datetime
def wish(request):
    date=datetime.datetime.now()
    my_dict={'insert_date':date}
    return render(request,'wish.html',context=my_dict)

def info(request):
    dt = datetime.datetime.now()
    name = "Abhinav Pandey"
    address = "Sri Krishna Nagar Colony, Buxar"
    phone = 9616693565
    my_dict1={'date':dt, 'name':name, 'address':address, 'phone':phone }
    return render(request,'info.html',context=my_dict1)