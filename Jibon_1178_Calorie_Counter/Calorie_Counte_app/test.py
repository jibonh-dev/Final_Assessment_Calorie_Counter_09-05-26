@login_required
def add_calorie(request):
    form = ConsumedCalorieForm(request.POST or None)

    if form.is_valid():

        profile = get_object_or_404(ProfileModel, user=request.user)
        today = timezone.now().date()

        # আজকের total calorie
        total_calories = (
            ConsumedCaloryModel.objects
            .filter(user=request.user, date=today)
            .aggregate(total=Sum('calorie'))['total'] or 0
        )

        new_calorie = form.cleaned_data['calorie']

        # limit check
        if total_calories + new_calorie > profile.bmr:
            messages.error(
                request,
                f"Daily calorie limit exceeded! Your limit is {profile.bmr:.0f} kcal."
            )
            return render(request, 'master/form.html', {'form': form})

        obj = form.save(commit=False)
        obj.user = request.user
        obj.save()

        messages.success(request, "Calorie added successfully!")
        return redirect('dashboard')

    return render(request, 'master/form.html', {'form': form})