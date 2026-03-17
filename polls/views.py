from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib import messages
from .forms import RegisterForm, LoginForm, PollVoteForm, PollCommentForm
from .models import PollVote, PollComment


def get_client_ip(request):
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        return x_forwarded_for.split(',')[0].strip()
    return request.META.get('REMOTE_ADDR')


def home(request):
    ip = get_client_ip(request)

    ip_vote_obj = PollVote.objects.filter(ip_address=ip).first()
    ip_voted = ip_vote_obj is not None
    ip_commented = PollComment.objects.filter(ip_address=ip).exists()

    comments = PollComment.objects.all().select_related('user')
    yes_count = PollVote.objects.filter(vote='yes').count()
    no_count = PollVote.objects.filter(vote='no').count()
    total = yes_count + no_count
    yes_pct = round((yes_count / total) * 100) if total else 0
    no_pct = 100 - yes_pct if total else 0

    vote_form = PollVoteForm()
    comment_form = PollCommentForm()

    if request.method == 'POST':
        action = request.POST.get('action')

        # --- VOTE (anyone, once per IP) ---
        if action == 'vote':
            if ip_voted:
                messages.info(request, 'Your device has already submitted a vote.')
            else:
                vote_form = PollVoteForm(request.POST)
                if vote_form.is_valid():
                    v = vote_form.save(commit=False)
                    v.ip_address = ip
                    v.save()
                    messages.success(request, 'Your vote has been submitted!')
                    return redirect('home')

        # --- COMMENT (logged-in only, once per IP) ---
        elif action == 'comment':
            if not request.user.is_authenticated:
                messages.warning(request, 'Please login to post a comment.')
            elif ip_commented:
                messages.info(request, 'Your device has already posted a comment.')
            else:
                comment_form = PollCommentForm(request.POST)
                if comment_form.is_valid():
                    c = comment_form.save(commit=False)
                    c.user = request.user
                    c.ip_address = ip
                    c.save()
                    messages.success(request, 'Your comment has been posted!')
                    return redirect('home')

    context = {
        'vote_form': vote_form,
        'comment_form': comment_form,
        'comments': comments,
        'ip_voted': ip_voted,
        'ip_commented': ip_commented,
        'yes_count': yes_count,
        'no_count': no_count,
        'total': total,
        'yes_pct': yes_pct,
        'no_pct': no_pct,
        'ip_vote_obj': ip_vote_obj,
    }
    return render(request, 'polls/home.html', context)


def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password'],
                first_name=form.cleaned_data['first_name'],
                last_name=form.cleaned_data['last_name'],
            )
            login(request, user)
            messages.success(request, f'Welcome, {user.first_name}! Your account has been created.')
            return redirect('home')
    else:
        form = RegisterForm()
    return render(request, 'polls/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        if '@' in username:
            try:
                user_obj = User.objects.get(email=username)
                username = user_obj.username
            except User.DoesNotExist:
                pass
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name or user.username}!')
            return redirect('home')
        else:
            messages.error(request, 'Invalid credentials. Please try again.')
    return render(request, 'polls/login.html', {})


def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('home')


def about_view(request):
    return render(request, 'polls/about.html')


def contact_view(request):
    return render(request, 'polls/contact.html')
