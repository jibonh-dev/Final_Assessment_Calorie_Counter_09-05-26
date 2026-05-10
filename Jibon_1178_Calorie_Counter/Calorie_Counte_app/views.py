from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth import login,authenticate,logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from Calorie_Counte_app.models import *
from Calorie_Counte_app.forms import *

from django.db.models import Sum
from django.utils import timezone



@login_required
def Home(request):

    profile, created = ProfileModel.objects.get_or_create(user=request.user)
    context = {
        'profile': profile
    }
    return render(request, 'Auth/home.html', context)


def register_page(request):
    form = RegisterForm(request.POST)
    if form.is_valid():
        form.save()
        return redirect('login_page')
    else:
        form = RegisterForm()
    return render(request, 'Auth/register.html', {'form': form})


def login_page(request):
    form = LoginForm(request, data=request.POST )
    if form.is_valid():
        login(request, form.get_user())
        return redirect('Home')
    else:
        form = LoginForm()
    return render(request, 'Auth/login.html', {'form': form})


@login_required
def logout_page(request):
    logout(request)
    return redirect('login_page')




@login_required
def profile_update(request):
    
    try:
        profile = ProfileModel.objects.get(user=request.user)
    except ProfileModel.DoesNotExist:
        profile = ProfileModel.objects.create(user=request.user)
        
    form = ProfileUpdateForm(request.POST or None, instance=profile)

    if form.is_valid():
        obj = form.save(commit=False)

        if obj.gender == 'Male':
            obj.bmr = 66 + (13.7 * obj.weight) + (5 * obj.height) - (6.8 * obj.age)
        else:
            obj.bmr = 655 + (9.6 * obj.weight) + (1.8 * obj.height) - (4.7 * obj.age)

        obj.user = request.user
        obj.save()
        return redirect('Home')

    return render(request, 'master/form.html', {'form': form})



@login_required
def daily_calories(request):
    data = ConsumedCaloryModel.objects.filter(user=request.user)
    return render(request, 'Crud/calorie_list.html', {'data': data})



@login_required
def add_calorie(request):
    form = ConsumedCalorieForm(request.POST or None)

    if form.is_valid():
        obj = form.save(commit=False)
        obj.user = request.user
        obj.save()
        return redirect('dashboard')
    form = ConsumedCalorieForm()
    return render(request, 'master/form.html', {'form': form})


@login_required
def add_calorie(request):
    form = ConsumedCalorieForm(request.POST or None)

    if form.is_valid():

        profile = get_object_or_404(ProfileModel, user=request.user)
        today = timezone.now().date()

        total_calories = (
            ConsumedCaloryModel.objects
            .filter(user=request.user, date=today)
            .aggregate(total=Sum('calorie'))['total'] or 0
        )

        new_calorie = form.cleaned_data['calorie']
        if total_calories + new_calorie > profile.bmr:
            messages.error(request,f"Daily calorie limit exceeded! Your limit is {profile.bmr:.0f} kcal.")
            return render(request, 'master/form.html', {'form': form})

        obj = form.save(commit=False)
        obj.user = request.user
        obj.save()

        messages.success(request, "Calorie added successfully!")
        return redirect('dashboard')

    return render(request, 'master/form.html', {'form': form})


@login_required
def update_calorie(request, id):
    data = get_object_or_404(ConsumedCaloryModel, id=id)
    form = ConsumedCalorieForm(request.POST, instance=data)

    if form.is_valid():
        obj = form.save(commit=False)
        obj.user = request.user
        obj.save()
        return redirect('dashboard')
    form = ConsumedCalorieForm(instance=data)
    return render(request, 'master/form.html', {'form': form})


@login_required
def delete_calorie(request, id):
    get_object_or_404(ConsumedCaloryModel, id=id).delete()
    return redirect('dashboard')



@login_required
def dashboard(request):
    profile = get_object_or_404(ProfileModel, user=request.user)
    today = timezone.now().date()

    total_calories = (
        ConsumedCaloryModel.objects
        .filter(user=request.user, date=today)
        .aggregate(total=Sum('calorie'))['total'] or 0
    )
    
    remaining_calories = max((profile.bmr or 0) - total_calories, 0)

    entries = ConsumedCaloryModel.objects.filter(user=request.user, date=today)

    context = {
        'profile': profile,
        'total_calories': total_calories,
        'remaining_calories': remaining_calories,
        'entries': entries,
    }
    
    return render(request, 'Crud/dashboard.html', context)