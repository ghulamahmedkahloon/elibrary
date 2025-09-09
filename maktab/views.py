from django.shortcuts import render, redirect
from .models import EBooksModel
from .forms import EBooksForm, RegistrationForm, LoginForm
from django.contrib.auth.models import User, auth
from django.contrib import messages  
from django.contrib.auth.decorators import login_required
# Create your views here.
def home(request):
    return render(request,'maktab/home.html')

def Registers(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            firstname = form.cleaned_data['first_name']
            lastname = form.cleaned_data['last_name']

        # Check if a user with the same username already exist
        if User.objects.filter(username = email).exists():
            messages.info(request,'User already exists')
            return render(request,'maktab/register.html')
        else:
            # Create a new user.
            register = User.objects.create_user(username=email,password=password,first_name = firstname,last_name = lastname)
            # No need to call save() after create_user as it is already saved and you are not creating user by a model.
            return redirect('login')
    else:
        form = RegistrationForm()
        return render(request,'maktab/register.html',{'form':form})
    

def Login(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password'] 

        user = auth.authenticate(username = email,password = password)

        if user is not None:
            auth.login(request, user)
            print('User logged in successfully')
            return redirect('home')
        else:
            form = LoginForm()
            messages.info(request,'Invalid Credentials')
            return render(request,'maktab/login.html',{'form':form})
    else:
        form = LoginForm()
        return render(request,'maktab/login.html',{'form':form})
    

def explore(request):
    edu_books = EBooksModel.objects.filter(category = 'Education')
    fiction_books = EBooksModel.objects.filter(category = 'Fiction')
    science_books = EBooksModel.objects.filter(category = 'Science')
    history_books = EBooksModel.objects.filter(category = 'History')
    philosiphy_books = EBooksModel.objects.filter(category = 'Philosiphy')
    return render(request, 'maktab/explore.html',{
        'edu_books': edu_books,
        'fiction_books': fiction_books,
        'science_books':science_books,
        'history_books': history_books,
        'philosiphy_books': philosiphy_books
    })



@login_required
def addBook(request, user_id):
    user = User.objects.get(id=user_id)
    if request.method == 'POST':
        form = EBooksForm(request.POST, request.FILES)
        if form.is_valid():
            book = form.save(commit=False)
            book.author = user.first_name + ' ' + user.last_name
            book.author_id = user.id
            print(book.author)
            book.save()
            print("\n\nBook saved successfully\n\n")
            return redirect('home')
        else:
            print(form.errors)
    else:
        form = EBooksForm()
    return render(request, 'maktab/addBook.html', {'form': form})

def contri(request,user_id):
    books = EBooksModel.objects.filter(author_id = user_id)
    return render(request,'maktab/contri.html',{'books': books})

def logout(request):
    auth.logout(request)
    return redirect('home')

def delete_book(request, book_id):
    book = EBooksModel.objects.filter(id = book_id)
    book.delete()
    return redirect('home')

def edit_book(request,book_id):
    book = EBooksModel.objects.get(id = book_id)
    if request.method == 'POST':
        # instance variable needs to be given if we need to save it in place of the previous entry
        form = EBooksForm(request.POST,request.FILES,instance = book)
        if form.is_valid():
            form.save()
            print('\n\nBook updated successfully.\n\n')
            return redirect('home')
        else:
            print(form.errors)
    else:
        form = EBooksForm(instance = book)
    return render(request,'maktab/edit_book.html',{'form':form,'book':book})

def viewBook(request,book_id):
    book = EBooksModel.objects.get(id = book_id)
    # \n is new line in python while <br/> is new line in html
    book.summary = book.summary.replace('\n','<br/>')
    return render(request,'maktab/viewBook.html',{'book': book})