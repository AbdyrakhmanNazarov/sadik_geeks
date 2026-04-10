from django.urls import path, include

urlpatterns = [
    path('todo/', include('api.todo.endpoints')),
    path('accounts/', include('api.accounts.endpoints'))
]