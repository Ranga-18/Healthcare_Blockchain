from datetime import datetime, timedelta
def to_datetime(datestring):  
    
    
    return datetime.strptime(datestring, '%d-%b-%Y %H:%M:%S')
#print(to_datetime('12-Nov-2024 23:29:11'))

# Get the current date and time
now = datetime.now()

# Define the range: yesterday and tomorrow
yesterday = to_datetime('12-Nov-2024 23:29:11')
tomorrow = to_datetime('12-Nov-2024 23:50:11')

# Check if the current date and time is between yesterday and tomorrow
if yesterday < now < tomorrow:
    print("The current date and time is within the range (yesterday to tomorrow).")
else:
    print("The current date and time is not within the range.")
