def banner_text(text):
    screen_width= 80
    if  len(text) > screen_width:
        raise  ValueError(f"String {text} is larger than screen_width")
    if text == "*":
        print(text*screen_width)
    else:
        # print("**{}**".format(text.center(screen_width -4 )))
        print(f"**{text.center(screen_width - 4)}**")


banner_text("*")
banner_text("Some random numbers")
banner_text("some strings")
banner_text("*")