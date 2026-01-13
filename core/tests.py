from django.test import TestCase
from .models import Client, Deal
from django.urls import reverse
from rest_framework.test import APITestCase


class ModelTest(TestCase):
    def test_client_creation(self):
        client = Client.objects.create(
            name="Test",
            phone="123",
            email="test@test.com"
        )
        self.assertEqual(str(client), "Test")

    def test_deal_relation(self):
        client = Client.objects.create(
            name="Client",
            phone="123",
            email="a@b.com"
        )
        deal = Deal.objects.create(
            client=client,
            title="Deal",
            amount=100,
            status="new"
        )
        self.assertEqual(deal.client.name, "Client")


class APITest(APITestCase):
    def test_client_api(self):
        response = self.client.get('/api/clients/')
        self.assertEqual(response.status_code, 200)

    def test_deal_filter(self):
        response = self.client.get('/api/deals/?status=new')
        self.assertEqual(response.status_code, 200)

