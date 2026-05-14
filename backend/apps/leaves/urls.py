from rest_framework.routers import DefaultRouter

from .views import LeaveRequestViewSet, LeaveTypeViewSet

router = DefaultRouter()
router.register("types", LeaveTypeViewSet, basename="leave-types")
router.register("requests", LeaveRequestViewSet, basename="leave-requests")

urlpatterns = router.urls
