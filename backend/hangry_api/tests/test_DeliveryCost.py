import pytest
from api.controllers import Delivery
from django_mock_queries.query import MockSet, MockModel

def test_LotsOfItems():
  #Arrange
  order = MockSet()
  order.add(MockModel(quantity=5))
  order.add(MockModel(quantity=5))
  order.add(MockModel(quantity=5))
  delivery_distance = 6
  #Act
  cost = Delivery.calculate(order,delivery_distance)
  #Assert
  assert cost == 7.5

def test_MiddleOfTheRoadItems():
  #Arrange
  order = MockSet()
  order.add(MockModel(quantity=2))
  order.add(MockModel(quantity=2))
  order.add(MockModel(quantity=2))
  delivery_distance = 4
  #Act
  cost = Delivery.calculate(order,delivery_distance)
  #Assert
  assert cost == 5


# A higher fee requires both the item count and distance to exceed their limits.
@pytest.mark.parametrize("quantity, distance", [(2, 1), (5, 6), (11, 3)])
def test_default_delivery_fee(quantity, distance):
  order = MockSet(MockModel(quantity=quantity))
  assert Delivery.calculate(order, distance) == 3.50
