def find_repeats(*counter):
    """Makes a list of keys with values greater than 1.

    counter: dictionary that maps from keys to counts

    returns: list of keys
    """
    counter1 = {counter: 2}
    return counter1[counter]
print(find_repeats('counter'))
