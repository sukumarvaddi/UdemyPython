def banner_text(text, width=80):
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