from abc import ABC, abstractmethod


class PaymentProcessor(ABC):
    @abstractmethod
    def pay(self, account_identifier: str, amount: float) -> bool:
        pass


class InternalBankProcessor(PaymentProcessor):
    def pay(self, account_identifier: str, amount: float) -> bool:
        print(f"[InternalBank] Списання {amount:.2f} грн з рахунку {account_identifier}")
        print("[InternalBank] Транзакцію успішно проведено через локальний кліринг.")
        return True


class GlobalPaySDK:
    def charge_customer(self, user_email: str, cents_amount: int, currency: str) -> dict:
        print(f"[GlobalPay SDK] Авторизація платежу для email: {user_email}")
        print(f"[GlobalPay SDK] Списано: {cents_amount} копійок ({currency})")
        return {"status": "SUCCESS", "tx_id": "GP-9841249"}


class GlobalPayAdapter(PaymentProcessor):
    def __init__(self, sdk: GlobalPaySDK):
        self.sdk = sdk

    def pay(self, account_identifier: str, amount: float) -> bool:
        cents = int(round(amount * 100))
        result = self.sdk.charge_customer(
            user_email=account_identifier,
            cents_amount=cents,
            currency="UAH",
        )
        return result.get("status") == "SUCCESS"


class CryptoPayService:
    """Сторонній криптошлюз з власним інтерфейсом."""

    def send_crypto_invoice(self, wallet_address: str, uah_sum: float) -> str:
        print(f"[CryptoPay] Створено крипто-транзакцію на адресу {wallet_address} на суму {uah_sum} грн")
        return "OK"


class CryptoPayAdapter(PaymentProcessor):
    def __init__(self, crypto_service: CryptoPayService):
        self.crypto_service = crypto_service

    def pay(self, account_identifier: str, amount: float) -> bool:
        response = self.crypto_service.send_crypto_invoice(
            wallet_address=account_identifier,
            uah_sum=amount,
        )
        return response == "OK"


class CheckoutService:
    def __init__(self, payment_processor: PaymentProcessor):
        self.payment_processor = payment_processor

    def checkout(self, customer_info: str, total_price: float) -> None:
        print(f"\n>>> [CHECKOUT] Початок оформлення замовлення на суму: {total_price:.2f} грн")
        is_paid = self.payment_processor.pay(customer_info, total_price)
        if is_paid:
            print(">>> [CHECKOUT] Оплата пройшла! Формуємо накладну для відправки.")
        else:
            print(">>> [CHECKOUT] Помилка оплати!")


if __name__ == "__main__":
    print("--- 1. ОПЛАТА ЧЕРЕЗ ВНУТРІШНІЙ БАНК ---")
    CheckoutService(InternalBankProcessor()).checkout("UA413007200000026001234567890", 3500.00)

    print("\n--- 2. ОПЛАТА ЧЕРЕЗ АДАПТЕР GLOBALPAY ---")
    CheckoutService(GlobalPayAdapter(GlobalPaySDK())).checkout("customer@gmail.com", 3500.00)

    print("\n--- 3. ОПЛАТА ЧЕРЕЗ АДАПТЕР CRYPTOPAY ---")
    CheckoutService(CryptoPayAdapter(CryptoPayService())).checkout("0x71C9A23F8B410D", 3500.00)