def find_gift_card_pair(prices: list[int], card: int) -> tuple[int, int] | None:
    """
    Given a sorted list of product `prices` and a target `card` amount,
    return the first pair of prices (price1, price2) from two different
    positions that sum to `card`, or None if no such pair exists.
    Must use O(1) extra space.
    """
    # TODO: write your opposite-end two-pointer solution here
    left=0
    right=len(prices)-1
    while(left<right):
       needed=prices[right] + prices[left]
       if(needed>card):
           right=right - 1
       elif(needed< card):
           left=left + 1
       else:
           if(needed==card):
              return (prices[left],prices[right])
            

