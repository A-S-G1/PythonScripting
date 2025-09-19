
responseCode = 200

match responseCode:
    case 200:
        print("healthy site and reachable")

    case 300:
        print("Seems off-track with access")

    case 400:
        print("Definitly off track")

    case _:
        print("Invalid code. Try again")


responseCode = 400

match responseCode:
    case 400:
        print("Error code not recognised.")

    case 401 | 402:
        print("Not found by server.")

    case 500:
        print("Server error.")

    case _:
        print("No valid match")


responseCode = 300

match int(str(responseCode)[0]):
    case 2:
        print("healthy site and reachable")

    case 3:
        print("Seems off-track with access")

    case 4:
        print("Definitly off track")

    case 5:
        print("Not reachable site")
