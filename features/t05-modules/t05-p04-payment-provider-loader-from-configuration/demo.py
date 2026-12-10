# Sample runner for Problem 5.4 - Payment Provider Loader from Configuration.

from payments import ProviderNotFoundError, get_provider

if __name__ == "__main__":
    config = {"provider": "razorpay"}

    # Dynamically load the configured provider and charge 500
    provider = get_provider(config["provider"])
    print(provider.charge(500))

    # Try an unknown provider to show ProviderNotFoundError
    try:
        get_provider("paypal")
    except ProviderNotFoundError as error:
        print(f"ProviderNotFoundError: {error}")
