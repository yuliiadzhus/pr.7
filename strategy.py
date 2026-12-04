from abc import ABC, abstractmethod


class ShippingStrategy(ABC):
    @abstractmethod
    def calculate(self, weight_kg: float, distance_km: float) -> float:
        pass


class PickupStrategy(ShippingStrategy):
    def calculate(self, weight_kg: float, distance_km: float) -> float:
        return 0.0


class CourierStrategy(ShippingStrategy):
    def calculate(self, weight_kg: float, distance_km: float) -> float:
        base_fee = 70.0
        distance_fee = distance_km * 5.0
        weight_fee = weight_kg * 2.5
        return round(base_fee + distance_fee + weight_fee, 2)


class ExpressDeliveryStrategy(ShippingStrategy):
    def calculate(self, weight_kg: float, distance_km: float) -> float:
        base_fee = 150.0
        cost = base_fee + (distance_km * 10.0)
        if weight_kg > 5.0:
            cost *= 1.3
        return round(cost, 2)


class PostMachineStrategy(ShippingStrategy):
    def calculate(self, weight_kg: float, distance_km: float) -> float:
        if weight_kg > 10.0:
            raise ValueError("Посилка занадто важка для комірки поштомату (макс. 10 кг)!")
        return 50.00


class OrderShippingContext:
    def __init__(self, strategy: ShippingStrategy):
        self._strategy = strategy

    def set_strategy(self, strategy: ShippingStrategy) -> None:
        self._strategy = strategy

    def calculate_delivery_cost(self, weight_kg: float, distance_km: float) -> float:
        return self._strategy.calculate(weight_kg, distance_km)


if __name__ == "__main__":
    weight = 6.0
    distance = 15.0

    context = OrderShippingContext(CourierStrategy())
    print(f"1. Кур'єрська доставка: {context.calculate_delivery_cost(weight, distance):.2f} грн")

    context.set_strategy(ExpressDeliveryStrategy())
    print(f"2. Експрес доставка: {context.calculate_delivery_cost(weight, distance):.2f} грн")

    context.set_strategy(PickupStrategy())
    print(f"3. Самовивіз: {context.calculate_delivery_cost(weight, distance):.2f} грн")

    context.set_strategy(PostMachineStrategy())
    print(f"4. Поштомат: {context.calculate_delivery_cost(weight, distance):.2f} грн")