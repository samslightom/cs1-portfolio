#NBAProspects.py


print("Welcome to the NBA Draft Prospect Evaluator!")


position = input("Enter the players position (guard, forward, or center):")

position = position.upper()


if position == "GUARD":
    points = float(input("Enter points per game:"))
    
    assists = float(input("Enter assists per game:"))
    
    threePercent = float(input("Enter three-point percentage:"))
    
    if points >= 18.0:
        
        if assists < 6.0:
            print("SCOUTING RESULT: SCORING SPECIALIST")
        
            
        if assists >= 6.0:
            
            if threePercent < 38.0:
                print("SCOUTING RESULT: FIRST-ROUND PROSPECT")
            if threePercent >= 38.0:
                print("SCOUTING RESULT: LOTTERY PICK")
                
    if points < 18.0:
        
        if assists >= 7.0:
             print("SCOUTING RESULT: PASS FIRST PROSPECT")
        
        if assists < 7.0:
            print("SCOUTING RESULT: NEEDS MORE DEVELOPMENT")
    
    

if position == "FORWARD":
    points = float(input("Enter points per game:"))
    
    rebounds = float(input("Enter rebounds per game:"))
    
    fieldPercent = float(input("Enter field-goal percentage:"))
    
    if points < 15.0:
        
        if rebounds >= 9.0:
            print("SCOUTING RESULT: DEFENSIVE/REBOUNDING SPECIALIST")
            
        if rebounds < 9.0:
            print("SCOUTING RESULT: NEEDS MORE DEVELOPMENT")
    if points >= 15.0:
        
        if rebounds < 7.0:
            print("SCOUTING RESULT: OFFENSIVE SPECIALIST")
            
        if rebounds >= 7.0:
            
            if fieldPercent < 50.0:
                print("SCOUTING RESULT: FIRST-ROUND PROSPECT")
                
            if fieldPercent >= 50.0:
                print("SCOUTING RESULT: LOTTERY PICK")
    
if position == "CENTER":
    
    rebounds = float(input("Enter rebounds per game:"))
    
    blocks = float(input("Enter blocks per game:"))
    
    fieldPercent = float(input("Enter field-goal percentage:"))
    
    if rebounds < 10.0:
        
        if blocks >= 2.5:
            print("SCOUTING REPORT: DEFENSIVE SPECIALIST")
            
        if blocks < 2.5:
            print("SCOUTING RESULT: NEEDS MORE DEVELOPMENT")
            
    if rebounds >= 10.0:
        
        if blocks < 2.0:
            print("SCOUTING RESULT: STRONG REBOUNDING PROSPECT")
            
        if blocks >= 2.0:
            
            if fieldPercent < 55.0:
                print("SCOUTING RESULT: FIRST-ROUND PROSPECT")
                
            if fieldPercent >= 55.0:
                print("SCOUTING RESULT: LOTTERY PICK")
