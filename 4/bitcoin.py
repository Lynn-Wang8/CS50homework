import sys
import requests

URL = "https://rest.coincap.io/v3/assets/bitcoin?apiKey=d1229d3834680098e391347414bae89d251f513f0e3cfe55c49a12b079ec6350"

def main():
    amount = get_amount()
    price = get_price()
    print(f"${amount * price:,.4f}")

def get_amount():
    try:
        return float(sys.argv[1])
    except IndexError:
        sys.exit("Missing command-line argument")
    except ValueError:
        sys.exit("Command-line argument is not a number")

def get_price():
    try:
        response = requests.get(URL)
        response.raise_for_status()
    except requests.RequestException:
        sys.exit("Failed to fetch price data")
    data = response.json()
    return float(data["data"]["priceUsd"])

if __name__ == "__main__":
    main()