from django.urls import path
from twitter_app import views
from .views import TweetListView,TweetDetailView,TweetCreateView,TweetUpdateView,TweetDeleteView
from users import views as user_views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('',views.TweetListView.as_view(),name='tweets-home'),
    path('tweets/new',views.TweetCreateView.as_view(),name='new_tweet'),
    path('tweets/<int:pk>',views.TweetDetailView.as_view(template_name='twitter_app/tweet_detail.html'),name='tweet_detail'),
    path('tweets/tweet_update/<int:pk>',views.TweetUpdateView.as_view(),name='tweet_update'),
    path('tweets/tweet_delete/<int:pk>',views.TweetDeleteView.as_view(),name='tweet_delete'),
    path('tweets/tweet_delete/<int:pk>',views.TweetDeleteView.as_view(),name='tweet_confirm_delete'),
    path('tweets/like/<int:pk>',views.put_likes,name='put_likes'),
    path('register/',user_views.register,name='register'),
    path('login/',user_views.login_view,name='login'),
    path('logout/',user_views.logout_view,name='logout'),
    path('analytics/',views.analytics,name='analytics'),
    path('tweets/<str:author__username>/',views.UserListView.as_view(),name='user_tweets'),
    path('create_profile/',user_views.profile,name='create_profile'),
    path('follow/<str:username>',views.follow,name='follow'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
