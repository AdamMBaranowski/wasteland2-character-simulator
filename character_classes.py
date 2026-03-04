# character_classes.py

CHARACTER_CLASSES = [
    {
        "name": "Assault",
        "requirements": {
            "AP": 9, #Typical Asault Rifle: 5 single, 7 headshot, 7 burst, 9 headshot burst.
            "RHB": 0, #Not a priority.
            "CC": 0, #Not a priority.
            "CI": 14, #CI 14 is the standard.
            "CTE": 9, #Not a priority. 9% is game's average.
            "CON": 26, #This is minimum.
            "CS": 2.0, #Moderate mobility.
            "SP_PL": 3, #Important.
            "CW": 45, #Armor up to 13, rifle is 11, ammo 10, total 33.
            "CON_PL": 9, #This is minimum.
            "ROV": 25, #Max range of Assault Riffle is 28, usual combat distance is 20. Base of 25 is sufficient. Sniper detects targets for Assault.
            "LR": 0, #Not important.
            "XP_B": 0, #Not a priority.
            "MCM": 0.0 #Does not need unless branches into melee.
        }
    },

{
        "name": "Brawler",
        "requirements": {
            "AP": 8, #AP 8 is the standard.
            "RHB": 0, #Not a priority.
            "CC": 0, #Not a priority.
            "CI": 14, #CI 14 is the standard.
            "CTE": 9, #As high as possible but not a priority. 9% is game's average.
            "CON": 26, #As high as possible.
            "CS": 2.4, #As high as possible.
            "SP_PL": 3, #Important.
            "CW": 45, #Armor up to 15, weapons combined up to 20, ammo 10, total 45.
            "CON_PL": 9, #Fighter. As high as possible.
            "ROV": 25, #Close range. Base sufficient. Not a priority.
            "LR": 0, #Not important.
            "XP_B": 0, #Not a priority.
            "MCM": 0.51 #As high as possible. Game's average is 0.51.
        }
    },
{
        "name": "Leader",
        "requirements": {
            "AP": 6, #Move 8 metres from sniper to assault 4 AP, using Field Medic 2AP.
            "RHB": 0, #Not a priority.
            "CC": 0, #Not a priority.
            "CI": 14, #CI 14 is the standard. This character goes last.
            "CTE": 0, #Not a priority.
            "CON": 0, #Not a priority.
            "CS": 2.0, #Move 8 metres from sniper to Assault 4 AP, using Field Medic 2AP.
            "SP_PL": 4, #Important.
            "CW": 57, #Weapons 10-13, Ammo 5, Armor 13, consummables. Not a priority.
            "CON_PL": 7, #Second wave fighter. Not a priority.
            "ROV": 25, #Close range. Base sufficient. Not a priority.
            "LR": 6, #Important. Want to reach 8m. Improves with skill.
            "XP_B": 0, #Bonus to LR not a priority.
            "MCM": 0.0 #Not a melee fighter.
        }
    },
    {
        "name": "Sniper",
        "requirements": {
            "AP": 9, #Aims at ~10AP, needs Quirks to achieve it.
            "RHB": 5, #Useful but not necessary (skill more important). Set to average of 5%.
            "CC": 0, #Useful but not necessary (skill more important)
            "CI": 14, #Aims at 14->16 CI
            "CTE": 0, #Rarely evades. Enemies out of range.
            "CON": 0, #Not important. Enemies out of range.
            "CS": 1.0, #Not important, does not move much in combat
            "SP_PL": 4, #Important: relies on boosting sniper skill ASAP
            "CW": 53, #Weapon: 25, sidearm: 5, armor: 13, ammo: 10, Total 53
            "CON_PL": 7, #Not important. Enemies out of range.
            "ROV": 28, #Outranges all assalt rifles, increased by Perception. 
            "LR": 0, #Not important. Not a Leader.
            "XP_B": 0, #Not important. Not a Leader.
            "MCM": 0.0 #Not important. Not a melee fighter.
        }
    }
    # Add more classes here
]
