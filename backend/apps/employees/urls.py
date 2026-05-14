from rest_framework.routers import DefaultRouter

from .views import EmployeeDocumentViewSet, EmployeeViewSet

router = DefaultRouter()
router.register("documents", EmployeeDocumentViewSet, basename="employee-documents")
router.register("", EmployeeViewSet, basename="employees")

urlpatterns = router.urls
