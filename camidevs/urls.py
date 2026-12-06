"""
URL configuration for camidevs project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from cuentas.views import DireccionEnvioViewSet, EntrarView

from rest_framework.routers import DefaultRouter

from catalogo.views import ConsultaViewSet, ProductoViewSet
from pedidos.views import PedidoViewSet

from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

router = DefaultRouter()
router.register('productos', ProductoViewSet)
router.register('consultas', ConsultaViewSet)
router.register('pedidos', PedidoViewSet, basename='pedidos')
router.register('direcciones', DireccionEnvioViewSet, basename='direcciones')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('catalogo.urls')),
    path('login/', EntrarView.as_view(), name='entrar'),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/', include(router.urls)),
    path('', include('django.contrib.auth.urls')),
    path('', include('cuentas.urls')),
]  + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
