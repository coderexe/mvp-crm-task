from rest_framework import generics
from .models import Client, Deal
from .serializers import ClientSerializer, DealSerializer

class ClientListAPI(generics.ListAPIView):
    queryset = Client.objects.all()
    serializer_class = ClientSerializer


class DealListAPI(generics.ListAPIView):
    serializer_class = DealSerializer

    def get_queryset(self):
        qs = Deal.objects.all()
        status = self.request.GET.get('status')
        if status:
            qs = qs.filter(status=status)
        return qs

