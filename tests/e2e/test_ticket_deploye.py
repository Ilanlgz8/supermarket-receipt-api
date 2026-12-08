"""Vérifier le ticket renvoyé par l'API déployée pour un panier de pommes."""

import json
import os
from urllib.request import Request, urlopen

import pytest

BASE_URL = os.environ.get("E2E_BASE_URL")

pytestmark = pytest.mark.skipif(
    not BASE_URL, reason="E2E_BASE_URL non définie : aucune API déployée"
)


def test_ticket_500_g_de_pommes() -> None:
    """Envoyer 500 g de pommes à l'API déployée et vérifier le ticket."""
    body = json.dumps({"items": [{"product_id": "apples", "quantity": 500}]}).encode()
    request = Request(
        f"{BASE_URL}/checkout",
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urlopen(request, timeout=5) as response:
        ticket = json.load(response)

    assert ticket["subtotal_cents"] == 100
    assert ticket["discount_cents"] == 20
    assert ticket["total_cents"] == 80
