from django.shortcuts import redirect, render
from django.views.generic import CreateView
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from .models import Perfume, Review
from .forms import PerfumeForm, ReviewForm

# Create your views here.

def homepage(request):
    return render(request,'homepage.html')


def perfume_list(request):
    perfumes = Perfume.objects.all()
    return render(request, 'perfume_list.html', {'perfumes': perfumes})

def perfume_detail(request, id):
    perfume = Perfume.objects.get(id=id)
    return render(request, 'perfume_detail.html', {'perfume': perfume})

# only the admin can create, edit and delete perfumes
@login_required
def perfume_create(request):
    if not request.user.is_superuser:
        return redirect('/perfumes')
    if request.method == 'POST':
        form = PerfumeForm(request.POST)
        if form.is_valid():
            perfume = form.save()
            return redirect('/perfumes')
    form = PerfumeForm()
    return render(request, 'perfume_form.html', {'form': form})


@login_required
def perfume_update(request, id):
    if not request.user.is_superuser:
        return redirect(f'/perfumes/{id}')
    perfume = Perfume.objects.get(id=id)
    if request.method == 'POST':
        form = PerfumeForm(request.POST, instance=perfume)
        if form.is_valid():
            perfume = form.save()
            return redirect('/perfumes')
    form = PerfumeForm(instance=perfume)
    return render(request, 'perfume_form.html', {'form': form})

@login_required
def perfume_delete(request, id):
    if not request.user.is_superuser:
        return redirect(f'/perfumes/{id}')
    perfume = Perfume.objects.get(id=id)
    perfume.delete()
    return redirect('/perfumes')


# any logged in user can add a review
@login_required
def review_create(request, id):
    perfume = Perfume.objects.get(id=id)
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            form.instance.perfume = perfume
            form.instance.created_by = request.user
            form.instance.reviewer_name = request.user.username
            form.save()
            return redirect(f'/perfumes/{perfume.id}')
    else:
        form = ReviewForm()
    return render(request, 'review_form.html', {'form': form, 'perfume': perfume})


# only the user who wrote the review can edit or delete it
@login_required
def review_update(request, id):
    review = Review.objects.get(id=id)
    if review.created_by != request.user:
        return redirect(f'/perfumes/{review.perfume.id}')
    if request.method == 'POST':
        form = ReviewForm(request.POST, instance=review)
        if form.is_valid():
            form.save()
            return redirect(f'/perfumes/{review.perfume.id}')
    else:
        form = ReviewForm(instance=review)
    return render(request, 'review_form.html', {'form': form, 'perfume': review.perfume})


@login_required
def review_delete(request, id):
    review = Review.objects.get(id=id)
    perfume_id = review.perfume.id
    if review.created_by == request.user:
        review.delete()
    return redirect(f'/perfumes/{perfume_id}')


class SignUpView(CreateView):
    template_name = "registration/signup.html"
    form_class = UserCreationForm
    success_url = "/auth/login"
