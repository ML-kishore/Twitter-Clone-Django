from django.shortcuts import render,get_object_or_404,redirect
from django.http import request
from django.views.generic import ListView,CreateView,DeleteView,UpdateView,DetailView
from django.contrib.auth.mixins import LoginRequiredMixin,UserPassesTestMixin
from .models import Tweets
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from .forms import TweetForm
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Count
from users.models import Follows
from django.urls import reverse_lazy

# Create your views here.
def home(request):
    return render(request,'twitter/base.html')

class TweetListView(LoginRequiredMixin,ListView):
    model = Tweets
    template_name = 'twitter_app/tweets.html'
    ordering_by = ['-date_posted']
    context_object_name = 'tweets'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        # Get all authors the current user follows
        following = Follows.objects.filter(
            follower=self.request.user
        ).values_list("following_id", flat=True)

        # Put them into context
        context["following"] = set(following)
        return context

    

class TweetDetailView(LoginRequiredMixin, DetailView):
    model = Tweets
    template_name = "twitter_app/tweet_detail.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        tweet = self.get_object()

        # Check if current user is following this tweet’s author
        is_following = Follows.objects.filter(
            follower=self.request.user,
            following=tweet.author
        ).exists()

        context["is_following"] = is_following
        return context



@method_decorator(login_required, name="dispatch")
class TweetCreateView(LoginRequiredMixin,CreateView):
    model = Tweets
    form_class = TweetForm
    template_name = 'twitter_app/post_tweet.html'
    success_url = reverse_lazy('tweets-home')
    def form_valid(self,form):
        form.instance.author =self.request.user
        return super().form_valid(form)
    
    
        
@method_decorator(login_required, name="dispatch")
class TweetUpdateView(LoginRequiredMixin,UserPassesTestMixin,UpdateView):
    model = Tweets
    form_class = TweetForm
    template_name = 'twitter_app/update_tweet.html'
    success_url = reverse_lazy('tweets-home')

    def form_valid(self,form):
        if form.instance.author == self.request.user:
            return super().form_valid(form)
        
    def test_func(self):
        tweet = self.get_object()
        return self.request.user == tweet.author
    

class TweetDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Tweets
    success_url = reverse_lazy('tweets-home')

    def test_func(self):
        tweet = self.get_object()
        return self.request.user == tweet.author
    
    
    
@login_required(login_url='login')
def put_likes(request,pk):
    tweet = get_object_or_404(Tweets,pk=pk)
    if request.user in tweet.likes.all():
        tweet.likes.remove(request.user)
    else:
        tweet.likes.add(request.user)
    messages.success(request,"Liked a Post")
    return redirect('tweet_detail',pk=pk)


@login_required(login_url='login')
def analytics(request):
    user = request.user
    print(user)
    current_user = User.objects.get(username=request.user)
    total_likes_given = Tweets.objects.filter(likes=user).count()
    total_tweets = Tweets.objects.filter(author=user).count()
    post_impressions = Tweets.objects.filter(author=user).aggregate(likes_bought=Count('likes'))
    followers_count = current_user.followers.count()
    following_count = current_user.following.count()
    
    
    return render(request, 'twitter_app/analytics.html', {
        'total_likes_given': total_likes_given,
        'total_tweets': total_tweets,
        'post_impressions': post_impressions['likes_bought'],
        'followers_count':followers_count,
        'following_count':following_count,
    })

@method_decorator(login_required,name="dispatch")
class UserListView(ListView):
    model = Tweets
    template_name = 'twitter_app/user_tweets.html'
    ordering = ['-date_posted']
    context_object_name = 'mytweets'

    def get_queryset(self):
        return super().get_queryset().filter(author__username=self.request.user.username)
    


@login_required(login_url='login')
def follow(request, username):
    target = get_object_or_404(User, username=username)
    relation = Follows.objects.filter(follower=request.user, following=target)

    if relation.exists():
        relation.delete()
        messages.info(request,f'Unfollowed {target}')
    else:
        Follows.objects.create(follower=request.user, following=target)
        messages.info(request,f'Started Following {target}')

    return redirect("tweets-home")
    




    
    




    

    


    


    



    