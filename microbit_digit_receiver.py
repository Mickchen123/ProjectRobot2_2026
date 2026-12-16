def on_data_received():
    message = serial.read_until(serial.delimiters(Delimiters.NewLine))

    if message == "1":
        basic.show_number(1)
    elif message == "2":
        basic.show_number(2)
    elif message == "3":
        basic.show_number(3)
    elif message == "0":
        basic.clear_screen()
    else:
        basic.show_string("?")


serial.on_data_received(serial.delimiters(Delimiters.NewLine), on_data_received)
basic.show_icon(IconNames.YES)