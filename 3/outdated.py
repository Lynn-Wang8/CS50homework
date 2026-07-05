month_map={"september":9,"october":10,"november":11,"december":12,
    "january":1,"february":2,"march":3,"april":4,"may":5,
    "june":6,"july":7,"august":8
}
while True:
    a=input()
    try:
        slash_parts = a.split("/")
        if len(slash_parts)==3:
            year=int(slash_parts[2])
            month=int(slash_parts[0])
            day=int(slash_parts[1])
            if 1 <= month <= 12 and 1 <= day <= 31:
                print(f"{year}-{month:02d}-{day:02d}")
                break
        comma_parts = a.split(", ")
        if len(comma_parts)==2:
            year =int(comma_parts[1])
            month, day=comma_parts[0].split(" ")
            month=month.lower()
            month=month_map[month]
            day=int(day)
            if 1 <= month <= 12 and 1 <= day <= 31:
                print(f"{year}-{month:02d}-{day:02d}")
                break
        continue
    except (ValueError, KeyError):  
        continue