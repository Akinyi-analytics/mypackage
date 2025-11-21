def top_n(items, n):
    """ This function returns the top n items in an array, in descending order.

    Arguments:
        items (array): list or array-like object
        n (int): number of items to return

    Return:
        array : top n items, in descending order

    Example:
        >>> ([8, 3, 2, 7, 4], 3) # top 3
        [8, 7, 4]
    """
    for i in range(n):              # keep sorting until we find top n items
        for j in range(len(items)-1-i):

            if items[j] > items[j+1]: #if the item is bigger than next item...
                items[j], items[j+1] = items[j+1], items[j]     #swap the two

    # Get the last two items
    top_n = items[-n:]

    #return in descending order
    return top_n[::-1]