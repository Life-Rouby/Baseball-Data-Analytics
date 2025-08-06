import csv

#set variable true
runAgain = True

#repeat loop if user decides to run the program again
while runAgain == True:
    print("--------------------------------------------------")
    print("---- Welcome to the MVP Batting Stats Finder: ----")
    print("--------------------------------------------------")
    toggle = False

    #ask user for year and take/ validate input
    while(toggle == False):
        yearQ = int(input("---- Enter the year (1911 - 2015): "))
        if (yearQ < 1911 or yearQ > 2015):
            print("---- Please enter a valid year! (1911 - 2015)")
            print("")
        else:
            print(f"--- Got it: {yearQ}")
            print("--------------------------------------------------")
            toggle = True

    #ask user for league and take/ validate input
    toggle = False
    while (toggle == False):
        leagueQ = input("---- Enter the league (AL/NL): ").upper()
        if (leagueQ != "AL" and leagueQ != "NL"):
            print("---- Please enter a valid league! (AL/NL)")
            print("")
        else:
            print(f"--- Got it: {leagueQ}")
            print("--------------------------------------------------")
            toggle = True

    #Find player ID
    with open("archive/AwardsPlayers.csv", newline='') as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                awardQ = "Most Valuable Player"
                if int(row["yearID"]) == yearQ and row["lgID"] == leagueQ and row["awardID"] == awardQ:
                    playerQ = row["playerID"]
                    break
            except ValueError:
                continue

    #Find player's name
    with open("archive/Master.csv", newline='') as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                if row["playerID"] == playerQ:
                    playerFirst = row["nameFirst"]
                    playerLast = row["nameLast"]
                    break
            except ValueError:
                continue

    #Find player's batting stats
    with open("archive/Batting.csv", newline='') as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                if row["playerID"] == playerQ and int(row["yearID"]) == yearQ: 
                    batterG = row["G"]
                    batterAB = row["AB"]
                    batterR = row["R"]
                    batterH = row["H"]
                    batter2B = row["2B"]
                    batter3B = row["3B"]
                    batterHR = row["HR"]
                    batterRBI = row["RBI"]
                    break
            except ValueError:
                continue

    #Display Info
    #print name
    print(f"---- {playerLast}, {playerFirst} - {yearQ}")
    #print stats
    print(f"-- Games: {batterG}")
    print(f"-- At Bats: {batterAB}")
    print(f"-- Runs: {batterR}")
    print(f"-- Hits: {batterH}")
    print(f"-- Doubles: {batter2B}")
    print(f"-- Triples: {batter3B}")
    print(f"-- Home Runs: {batterHR}")
    print(f"-- Runs Batted In: {batterRBI}")
    print("--------------------------------------------------")

    #ask user if they want to see another MVP's stats
    toggle = False
    #loop to determine if user wants to run again, with input validation
    while toggle == False:
        yesOrNo = input("Would you like to run the program again? (Y/N): ").upper()
        if (yesOrNo != 'Y' and yesOrNo != 'N'):
            print("Please enter a valid input (Y/N)!")
        else:
            toggle = True
    
    print("--------------------------------------------------")

    #determine if program is run again based on user input
    if yesOrNo == 'Y':
        runAgain = True
    else:
        print("Have a good day!")
        print("--------------------------------------------------")
        runAgain = False