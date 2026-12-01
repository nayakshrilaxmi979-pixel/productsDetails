import sys

def checkReturn(days):
    if days <= 7:
        return "Product is eligible to return"
    else:
        return "Product is not eligible to return"

if __name__ == "__main__":
    name = sys.argv[1]
    product = sys.argv[2]
    days = int(sys.argv[3])

    status = checkReturn(days)

    print("Product Details:")
    print("Customer name:", name)
    print("Product name:", product)
    print("Days since delivery:", days)
    print("Status:", status)