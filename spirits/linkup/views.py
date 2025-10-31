from django.shortcuts import render
from .models import linkup
from .forms import linkform ,UserRegistrationForm
from django.shortcuts import get_object_or_404 ,redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib.auth.models import User
# Create your views here.
def index(request):
    return render(request, 'index.html')


####################  ..ALL LIST SHOW ...............
def linklist(request):
  links=  linkup.objects.all().order_by('-created_at')

  return render(request,'link_list.html',{'links':links})


#................CREATE  LINK.......................
@login_required
def link_create(request):
   if request.method== "POST":
     form = linkform(request.POST, request.FILES)
     #ATA SAVE KORAR METHOD 
     if form.is_valid():
        link = form.save(commit=False)  
        link.user = request.user       
        link.save()
        return redirect('linklist')
   
   else:
      form = linkform()
   return render(request, 'link_form.html' ,{'form': form})


#######################  ....EDIT FINCTION...........................
@login_required
def link_edit(request,link_id):
   links= get_object_or_404(linkup ,pk=link_id, user=request.user)

   if request.method == 'POST':
     form = linkform(request.POST, request.FILES, instance= links)

     if form.is_valid():
        links = form.save(commit=False)  
        links.user = request.user       
        links.save()
        return redirect('linklist') 
      
   else:
      form = linkform(instance=links)
   return render(request, 'link_form.html' ,{'form': form})

    
#############............DELETE LINK....................
@login_required
def link_delete(request,link_id):
  links= get_object_or_404(linkup, pk=link_id, user=request.user)

  if request.method=='POST':
     links.delete()
     return redirect('linklist')  
  return render(request, 'link_confirm_deletion.html' ,{'linkup': linkup})
  
############........register..............
def register(request):
   if request.method=='POST':
      form= UserRegistrationForm(request.POST)
      if form.is_valid():
         user=form.save(commit=False)
         user.set_password(form.cleaned_data['password1'])
         user.save()
         login(request,user)
         return redirect ('linklist')
      else:
           
            print(form.errors) 
            return render(request, 'registration/register.html', {'form': form})
   else:
     form = UserRegistrationForm()


     return render(request, 'registration/register.html' ,{'form': form}) 
   

#######..........user info...............
@login_required
def user_info(request,user_id):
   user_obj = get_object_or_404(User, id=user_id)    
   links=  linkup.objects.filter(user=user_obj)
   return render(request, 'user_info.html', {'links':links} )

