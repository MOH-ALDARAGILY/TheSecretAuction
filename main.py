# Import Logo From art Module
from art import logo

# Show The Logo And Greet The Bidders
print(logo)
print("Welcome to the secret auction program.")

# Empty Dictionary For The Bidders
bids = {}


# Function to Add Each Bid to The Dictionary
def add_bid(_bidder, _bid):
    bids[_bidder] = _bid


is_more_bidders = "yes"

# Loop Till There is no More Bidders
while is_more_bidders == "yes":
    # Ask Current Bidder About His Name
    bidder = input("What is your name?: ")
    # Ask About His Bid
    bid = int(input("What's your bid?: $"))

    # Ask if There Are More Bidders
    is_more_bidders = input(
        'Are there any other bidders? Type "Yes" or "No".\n'
    ).lower()

    # Call add_bid Function to Add The Current bid to The Dictionary
    add_bid(bidder, bid)

    # Check Invalid Input
    if is_more_bidders != "yes" and is_more_bidders != "no":
        print("Invalid Input! Exit.")
        break


# Function to Find The Winner (The Bidder With The Highest Bid)
def find_winner(_bids):
    _winner_bid_bidder = ""
    _winner_bid_bid = 0

    for _bidder in _bids:
        _bid = _bids[_bidder]

        if _bid > _winner_bid_bid:
            _winner_bid_bidder = _bidder
            _winner_bid_bid = _bid

    # Return The Winner
    return {_winner_bid_bidder: _winner_bid_bid}


# Call The find_winner Function to Get The Winner
winner_bid = find_winner(bids)

# Get The key (The Bidder)
winner_bid_bidder = next(iter(winner_bid))
# Get His Bid
winner_bid_bid = winner_bid[winner_bid_bidder]

# Show The Winner
print(f"Winner: {winner_bid_bidder}, bid: {winner_bid_bid}")
