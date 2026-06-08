def banner_text(text:str = " ", width:int = 80) -> None:
    """
    Displays the text in the center of the screen that is equal to the passed in width. The Text is prefixed with two
    asterisks at the beginning and end of the screen .
    :param text: The text to display in the center of the screen.
    :param width: The width of the screen.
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
banner_text("some strings", 80)
banner_text("*")