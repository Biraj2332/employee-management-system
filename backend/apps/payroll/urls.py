from rest_framework.routers import DefaultRouter

from .views import PayPeriodViewSet, PayslipViewSet

router = DefaultRouter()
router.register("periods", PayPeriodViewSet, basename="pay-periods")
router.register("payslips", PayslipViewSet, basename="payslips")

urlpatterns = router.urls
