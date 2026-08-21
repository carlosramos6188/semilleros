from django.urls import path

from .views import lista_auditoria

urlpatterns = [

    path(

        "",

        lista_auditoria,

        name="auditoria"

    ),

]