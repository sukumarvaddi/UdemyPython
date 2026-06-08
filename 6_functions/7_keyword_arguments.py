def banner_text(text=" ", width=80):
    """
    Displays text where text is in the center of the screen of given width   and is prefixed and suffixed with two
    asterisks .
    :param text: text to display
    :param width: screen width
    :return: None

    """
    if  len(text) > width:
        print("The text is too long. Please enter a shorter text.")
    if text == "*":
        print(text *  width)
    else:
        # print("**{}**".format(text.center(screen_width -4 )))
        print(f"**{text.center(width - 4)}**")


banner_text("*")
banner_text("Some random numbers",80)
banner_text(width=60)
banner_text("some strings", 80)
banner_text("*")

print(banner_text.__doc__)