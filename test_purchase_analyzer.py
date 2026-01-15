import os
import tempfile
from purchase_analyzer import (
    read_purchases,
    count_errors,
    total_spent,
    spent_by_category,
    top_n_expensive
)

def test_read_valid_purchases():
    content = "2025-09-01;food;Milk;1.20;2\n2025-09-02;transport;Bus;1.50;4\n"
    with tempfile.NamedTemporaryFile(mode='w', delete=False) as f:
        f.write(content)
        path = f.name

    try:
        purchases = read_purchases(path)
        assert len(purchases) == 2
        assert purchases[0]['name'] == 'Milk'
        assert purchases[0]['total'] == 2.4
    finally:
        os.unlink(path)


def test_skip_invalid_price():
    content = "2025-09-01;food;Apple;;1\n"
    with tempfile.NamedTemporaryFile(mode='w', delete=False) as f:
        f.write(content)
        path = f.name

    try:
        purchases = read_purchases(path)
        assert len(purchases) == 0
    finally:
        os.unlink(path)


def test_skip_negative_qty():
    content = "2025-09-01;food;Bread;1.00;-1\n"
    with tempfile.NamedTemporaryFile(mode='w', delete=False) as f:
        f.write(content)
        path = f.name

    try:
        purchases = read_purchases(path)
        assert len(purchases) == 0
    finally:
        os.unlink(path)


def test_total_spent():
    purchases = [
        {'price': 2.0, 'qty': 3, 'total': 6.0},
        {'price': 1.5, 'qty': 2, 'total': 3.0}
    ]
    assert total_spent(purchases) == 9.0


def test_spent_by_category():
    purchases = [
        {'category': 'food', 'total': 5.0},
        {'category': 'transport', 'total': 3.0},
        {'category': 'food', 'total': 2.0}
    ]
    result = spent_by_category(purchases)
    assert result['food'] == 7.0
    assert result['transport'] == 3.0


def test_top_n_expensive():
    purchases = [
        {'name': 'A', 'category': 'x', 'total': 10.0},
        {'name': 'B', 'category': 'y', 'total': 20.0},
        {'name': 'C', 'category': 'z', 'total': 5.0},
        {'name': 'D', 'category': 'w', 'total': 15.0}
    ]
    top = top_n_expensive(purchases, n=3)
    assert [p['name'] for p in top] == ['B', 'D', 'A']