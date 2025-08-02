from django.contrib import admin
from django.urls import path, include

admin.site.site_header = "Hello Admin"
admin.site.site_title = "Hello Icecream Portal"
admin.site.index_title = "Welcome to Icecream Admin Portal"


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('Home.urls')),  # Let Home.urls handle routing like 'about/', 'icecream/', etc.
]
