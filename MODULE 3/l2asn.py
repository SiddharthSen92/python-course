def shutdown():
    answer = input("Do you want to shut down? (Yes/No): ")

    if answer == "Yes":
        print("Shutting down...")
    elif answer == "No":
        print("Abort shutdown!")
    else:
        print("Sorry, invalid input!")

shutdown()