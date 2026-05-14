from rest_framework.routers import DefaultRouter

from .views import DepartmentViewSet, DesignationViewSet

router = DefaultRouter()
router.register("designations", DesignationViewSet, basename="designations")
router.register("", DepartmentViewSet, basename="departments")

urlpatterns = router.urls
