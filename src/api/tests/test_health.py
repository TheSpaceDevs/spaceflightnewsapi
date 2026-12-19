from typing import Any

import dns.asyncresolver
import dns.resolver
import pytest
from django.test import Client


@pytest.mark.django_db
def test_health_page_is_ok_when_the_pod_hostname_does_not_resolve(client: Client, monkeypatch: Any) -> None:
    async def nxdomain(*args: Any, **kwargs: Any) -> None:
        raise dns.resolver.NXDOMAIN

    monkeypatch.setattr(dns.asyncresolver.Resolver, "resolve", nxdomain)

    response = client.get("/health/", HTTP_ACCEPT="application/json")

    assert response.status_code == 200, response.content
